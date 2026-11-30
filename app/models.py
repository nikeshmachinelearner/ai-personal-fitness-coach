from pydantic import BaseModel, Field

class FitnessProfile(BaseModel):
    name: str
    gender: str
    age: int = Field(..., ge=13, le=100)
    weight: float = Field(..., gt=0)
    height: float = Field(..., gt=0)
    activity_level: str
    goal: str

