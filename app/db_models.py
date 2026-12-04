# app/db_models.py

from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)

    gender = Column(String)
    age = Column(Integer)

    weight = Column(Float)
    height = Column(Float)

    activity_level = Column(String)
    goal = Column(String)

from sqlalchemy import DateTime, ForeignKey
from datetime import datetime

class WeightEntry(Base):

    __tablename__ = "weight_entries"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    weight = Column(Float)

    recorded_at = Column(
        DateTime,
        default=datetime.utcnow
    )