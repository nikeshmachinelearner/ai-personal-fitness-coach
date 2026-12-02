from pydantic import BaseModel, Field, EmailStr
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class FitnessProfile(BaseModel):
    name: str
    gender: str
    age: int = Field(..., ge=13, le=100)
    weight: float = Field(..., gt=0)
    height: float = Field(..., gt=0)
    activity_level: str
    goal: str

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)
    gender = Column(String)
    age = Column(Integer)
    weight = Column(Float)
    height = Column(Float)
    activity_level = Column(String)
    goal = Column(String)

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    gender: str
    age: int
    weight: float
    height: float
    activity_level: str
    goal: str