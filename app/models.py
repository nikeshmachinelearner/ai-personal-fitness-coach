from pydantic import BaseModel, Field

class FitnessProfile(BaseModel):
    name: str
    age: int = Field(..., ge=13,le=100)
    weight: float = Field(..., gt=0)
    height:float = Field(..., gt=0)
    goal:str