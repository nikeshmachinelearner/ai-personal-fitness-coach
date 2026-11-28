from fastapi import FastAPI
from app.models import FitnessProfile


app = FastAPI()

@app.get("/")
def root():
    return{
        # "message": "AI Personal Fitness Coach"
        "project": "AI Personal Fitness Coach",
        "version": "0.1"
    }

@app.post("/profile")
def create_profile(profile: FitnessProfile):
    return {
        "status": "success",
        "profile":profile
    }

