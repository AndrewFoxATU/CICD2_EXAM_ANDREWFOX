from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, UniqueConstraint

class Base(DeclarativeBase):
    pass

class AuthorDB(Base):
    __tablename__ = "Authors"
    id : Mapped[int] = mapped_column(Integer, primary_key = True, index = True)
    name : Mapped[str] = mapped_column(String, nullable=False)
    email : Mapped[str] = mapped_column(String, nullable=False)
    year_started : Mapped[int] = mapped_column(Integer, nullable=False)

class BookDB(Base):
    __tablename__ = "Books"
    id : Mapped[int] = mapped_column(Integer, primary_key = True, index = True)
    title : Mapped[str] = mapped_column(String, nullable=False)
    page : Mapped[str] = mapped_column(String, nullable=False)
    authors_id : Mapped[int] = mapped_column(Integer, ForeignKey("Authors.id", ondelete="CASCADE"))

