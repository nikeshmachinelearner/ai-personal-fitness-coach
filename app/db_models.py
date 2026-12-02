from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String, Float


class Base(DeclarativeBase):
    pass


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    email = Column(
        String,
        unique=True
    )

    password = Column(String)

    gender = Column(String)

    age = Column(Integer)

    weight = Column(Float)

    height = Column(Float)

    activity_level = Column(String)

    goal = Column(String)