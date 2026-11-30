from fastapi import FastAPI
from app.models import FitnessProfile
from app.services import calculate_bmi, bmi_category
from app.services import (
    calculate_bmr,
    calculate_tdee,
    calorie_goal
)

from app.services import generate_workout_plan
from app.database import engine
from app.db_models import Base
from sqlalchemy.orm import Session
from fastapi import Depends

from app.database import get_db
from app.db_models import User

Base.metadata.create_all(bind=engine)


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

@app.post("/bmi")
def calculate_user_bmi(profile: FitnessProfile):

    bmi = calculate_bmi(
        profile.weight,
        profile.height
    )

    category = bmi_category(bmi)

    return {
        "name": profile.name,
        "bmi": bmi,
        "category": category
    }

@app.post("/calories")
def calorie_calculator(profile: FitnessProfile):

    bmr = calculate_bmr(
        profile.weight,
        profile.height,
        profile.age,
        profile.gender
    )

    tdee = calculate_tdee(
        bmr,
        profile.activity_level
    )

    target = calorie_goal(
        tdee,
        profile.goal
    )

    return {
        "name": profile.name,
        "bmr": bmr,
        "tdee": tdee,
        "goal": profile.goal,
        "recommended_calories": target
    }

@app.post("/workout-plan")
def workout_plan(profile: FitnessProfile):

    plan = generate_workout_plan(
        profile.goal
    )

    return {
        "name": profile.name,
        "goal": profile.goal,
        "workout_plan": plan
    }

@app.post("/users")
def create_user(
    profile: FitnessProfile,
    db: Session = Depends(get_db)
):

    user = User(
        name=profile.name,
        gender=profile.gender,
        age=profile.age,
        weight=profile.weight,
        height=profile.height,
        activity_level=profile.activity_level,
        goal=profile.goal
    )

    db.add(user)

    db.commit()                                                                                   

    db.refresh(user)

    return {
        "id": user.id,
        "name": user.name
    }


