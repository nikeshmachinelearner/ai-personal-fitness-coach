def calculate_bmi(weight, height):
    height_m = height/100
    bmi = weight/(height_m**2)
    return round(bmi,2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"

    elif bmi < 30:
        return "Overweight"

    return "Obese"

def calculate_bmr(weight, height, age, gender):

    gender = gender.lower()

    if gender == "male":
        return round(
            (10 * weight)
            + (6.25 * height)
            - (5 * age)
            + 5
        )

    return round(
        (10 * weight)
        + (6.25 * height)
        - (5 * age)
        - 161
    )

def calculate_tdee(bmr, activity_level):

    multipliers = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "athlete": 1.9
    }

    return round(
        bmr * multipliers.get(
            activity_level.lower(),
            1.2
        )
    )

#goal recommendation logic 
def calorie_goal(tdee, goal):

    goal = goal.lower()

    if goal == "fat_loss":
        return tdee - 500

    if goal == "muscle_gain":
        return tdee + 300

    return tdee

#generate workout plan

def generate_workout_plan(goal):

    goal = goal.lower()

    plans = {
        "fat_loss": {
            "days_per_week": 5,
            "cardio": "30-45 minutes",
            "strength_training": True,
            "focus": "calorie burning"
        },

        "muscle_gain": {
            "days_per_week": 6,
            "cardio": "10-15 minutes",
            "strength_training": True,
            "focus": "hypertrophy"
        },

        "maintenance": {
            "days_per_week": 4,
            "cardio": "20 minutes",
            "strength_training": True,
            "focus": "general fitness"
        }
    }

    return plans.get(
        goal,
        plans["maintenance"]
    )

