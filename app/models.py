from pydantic import BaseModel, Field, EmailStr


class FitnessProfile(BaseModel):
    name: str
    gender: str
    age: int = Field(..., ge=13, le=100)
    weight: float = Field(..., gt=0)
    height: float = Field(..., gt=0)
    activity_level: str
    goal: str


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


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class WeightEntryCreate(BaseModel):
    weight: float = Field(
        ...,
        gt=0
    )


class ChatRequest(BaseModel):
    message: str



class ChatResponse(BaseModel):
    response: str



