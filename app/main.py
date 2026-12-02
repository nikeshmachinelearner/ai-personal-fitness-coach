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
from fastapi import HTTPException


from app.database import get_db
from app.db_models import User
from app.auth import hash_password
from app.models import UserRegister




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

@app.get("/users")
def get_users(
    db: Session = Depends(get_db)
):
    users = db.query(User).all()

    return users



@app.get("/users/{user_id}")
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


@app.put("/users/{user_id}")
def update_user(
    user_id: int,
    profile: FitnessProfile,
    db: Session = Depends(get_db)
):

    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.name = profile.name
    user.gender = profile.gender
    user.age = profile.age
    user.weight = profile.weight
    user.height = profile.height
    user.activity_level = profile.activity_level
    user.goal = profile.goal

    db.commit()
    db.refresh(user)

    return user

@app.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.delete(user)
    db.commit()

    return {
        "message": "User deleted"
    }


@app.post("/register")
def register_user(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):

    existing_user = (
        db.query(User)
        .filter(
            User.email == user_data.email
        )
        .first()
    )

    if existing_user:
        return {
            "error": "Email already exists"
        }

    user = User(
        name=user_data.name,
        email=user_data.email,
        password=hash_password(
            user_data.password
        ),
        gender=user_data.gender,
        age=user_data.age,
        weight=user_data.weight,
        height=user_data.height,
        activity_level=user_data.activity_level,
        goal=user_data.goal
    )

    db.add(user)

    db.commit()

    db.refresh(user)

    return {
        "message": "User registered",
        "user_id": user.id
    }





