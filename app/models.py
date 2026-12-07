from pydantic import BaseModel, EmailStr, Field


class FitnessProfile(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    gender: str = Field(..., min_length=1, max_length=30)
    age: int = Field(..., ge=13, le=100)
    weight: float = Field(..., gt=0, le=500)
    height: float = Field(..., gt=0, le=300)
    activity_level: str
    goal: str


class UserRegister(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=72)
    gender: str = Field(..., min_length=1, max_length=30)
    age: int = Field(..., ge=13, le=100)
    weight: float = Field(..., gt=0, le=500)
    height: float = Field(..., gt=0, le=300)
    activity_level: str
    goal: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class WeightEntryCreate(BaseModel):
    weight: float = Field(..., gt=0, le=500)


class ChatMessage(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)

class GoalCreate(BaseModel):

    target_weight: float = Field(
        ...,
        gt=0
    )
