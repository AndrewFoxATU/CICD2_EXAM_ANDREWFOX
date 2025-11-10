import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app, get_db
from app.models import Base

TEST_DB_URL = "sqlite+pysqlite://"

engine = create_engine(
    TEST_DB_URL,
    future=True,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool, 
)

TestingSessionLocal = sessionmaker(bind=engine, expire_on_commit=False, future=True)

Base.metadata.create_all(bind=engine)

@pytest.fixture
def client():
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
            db.commit()
        except:
            db.rollback()
            raise
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c

def test_put_user(client):
    r = client.post("/api/authors", json= {
        "id": 1,
        "name": "string",
        "email": "user@example.com",
        "year_started": 1900
    })
    u = r.json()

    r2 = client.put(f"/api/authors/{u['id']}", json = {
        "id": 1,
        "name": "string2",
        "email": "user@example.com",
        "year_started": 1900
    })

    assert r2.status_code == 200
    assert r2.json()["name"] == "string2"