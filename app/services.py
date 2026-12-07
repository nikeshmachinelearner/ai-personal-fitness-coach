VALID_ACTIVITY_LEVELS = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "athlete": 1.9,
}


VALID_GOALS = {
    "fat_loss",
    "maintenance",
    "muscle_gain",
}


def normalize_value(value: str) -> str:
    """Convert user input into a consistent internal format."""

    return value.strip().lower().replace(" ", "_")


# ============================================================
# BMI
# ============================================================


def calculate_bmi(
    weight: float,
    height: float,
) -> float:
    """
    Calculate BMI using weight in kilograms
    and height in centimeters.
    """

    if weight <= 0:
        raise ValueError(
            "weight must be greater than zero"
        )

    if height <= 0:
        raise ValueError(
            "height must be greater than zero"
        )

    height_m = height / 100

    bmi = weight / (height_m ** 2)

    return round(bmi, 2)


def bmi_category(bmi: float) -> str:
    """
    Return a general BMI screening category.

    BMI is an estimate and does not directly
    measure body composition.
    """

    if bmi < 18.5:
        return "Underweight"

    if bmi < 25:
        return "Normal Weight"

    if bmi < 30:
        return "Overweight"

    return "Obese"


# ============================================================
# BMR, TDEE AND CALORIE TARGET
# ============================================================


def calculate_bmr(
    weight: float,
    height: float,
    age: int,
    gender: str,
) -> int:
    """
    Estimate BMR using the Mifflin-St Jeor equation.

    Inputs:
    - weight in kilograms
    - height in centimeters
    - age in years
    - gender: male or female

    This is an educational estimate.
    """

    if weight <= 0:
        raise ValueError(
            "weight must be greater than zero"
        )

    if height <= 0:
        raise ValueError(
            "height must be greater than zero"
        )

    if age <= 0:
        raise ValueError(
            "age must be greater than zero"
        )

    normalized_gender = normalize_value(gender)

    base_bmr = (
        (10 * weight)
        + (6.25 * height)
        - (5 * age)
    )

    if normalized_gender == "male":
        return round(base_bmr + 5)

    if normalized_gender == "female":
        return round(base_bmr - 161)

    raise ValueError(
        "gender must be 'male' or 'female' "
        "for this BMR estimate"
    )


def calculate_tdee(
    bmr: float,
    activity_level: str,
) -> int:
    """
    Estimate TDEE by multiplying BMR by
    an activity factor.
    """

    if bmr <= 0:
        raise ValueError(
            "bmr must be greater than zero"
        )

    normalized_level = normalize_value(
        activity_level
    )

    multiplier = VALID_ACTIVITY_LEVELS.get(
        normalized_level
    )

    if multiplier is None:
        allowed = ", ".join(
            VALID_ACTIVITY_LEVELS.keys()
        )

        raise ValueError(
            "activity_level must be one of: "
            f"{allowed}"
        )

    return round(bmr * multiplier)


def calorie_goal(
    tdee: float,
    goal: str,
) -> int:
    """
    Adjust estimated maintenance calories
    according to the user's fitness goal.
    """

    if tdee <= 0:
        raise ValueError(
            "tdee must be greater than zero"
        )

    normalized_goal = normalize_value(goal)

    if normalized_goal == "fat_loss":
        return round(tdee - 500)

    if normalized_goal == "muscle_gain":
        return round(tdee + 300)

    if normalized_goal == "maintenance":
        return round(tdee)

    allowed = ", ".join(
        sorted(VALID_GOALS)
    )

    raise ValueError(
        f"goal must be one of: {allowed}"
    )


# ============================================================
# WORKOUT RECOMMENDATION
# ============================================================


def generate_workout_plan(
    goal: str,
) -> dict:
    """Generate a simple rule-based workout plan."""

    normalized_goal = normalize_value(goal)

    plans = {
        "fat_loss": {
            "days_per_week": 5,
            "cardio": "30-45 minutes",
            "strength_training": True,
            "focus": (
                "General fitness and energy expenditure"
            ),
        },
        "muscle_gain": {
            "days_per_week": 5,
            "cardio": "10-20 minutes",
            "strength_training": True,
            "focus": (
                "Progressive resistance training"
            ),
        },
        "maintenance": {
            "days_per_week": 4,
            "cardio": "20-30 minutes",
            "strength_training": True,
            "focus": (
                "Balanced general fitness"
            ),
        },
    }

    plan = plans.get(normalized_goal)

    if plan is None:
        allowed = ", ".join(
            sorted(plans.keys())
        )

        raise ValueError(
            f"goal must be one of: {allowed}"
        )

    return plan


# ============================================================
# WEIGHT PROGRESS
# ============================================================


def calculate_progress_stats(
    entries,
) -> dict:
    """
    Calculate starting weight, current weight,
    total weight change, and entry count.

    Entries must be ordered from oldest to newest.
    """

    if not entries:
        return {
            "starting_weight": None,
            "current_weight": None,
            "weight_change": 0.0,
            "total_entries": 0,
        }

    starting_weight = float(
        entries[0].weight
    )

    current_weight = float(
        entries[-1].weight
    )

    weight_change = (
        current_weight - starting_weight
    )

    return {
        "starting_weight": round(
            starting_weight,
            2,
        ),
        "current_weight": round(
            current_weight,
            2,
        ),
        "weight_change": round(
            weight_change,
            2,
        ),
        "total_entries": len(entries),
    }


# ============================================================
# NUTRITION RECOMMENDATION
# ============================================================


def nutrition_recommendation(
    weight: float,
    tdee: float,
    goal: str,
) -> dict:
    """
    Generate educational calorie and macronutrient
    estimates.

    These values do not replace guidance from a
    registered dietitian or medical professional.
    """

    if weight <= 0:
        raise ValueError(
            "weight must be greater than zero"
        )

    if tdee <= 0:
        raise ValueError(
            "tdee must be greater than zero"
        )

    normalized_goal = normalize_value(goal)

    if normalized_goal == "fat_loss":
        calories = tdee - 500
        protein = weight * 2.2
        fat = weight * 0.8

    elif normalized_goal == "muscle_gain":
        calories = tdee + 300
        protein = weight * 2.0
        fat = weight * 1.0

    elif normalized_goal == "maintenance":
        calories = tdee
        protein = weight * 1.8
        fat = weight * 0.8

    else:
        allowed = ", ".join(
            sorted(VALID_GOALS)
        )

        raise ValueError(
            f"goal must be one of: {allowed}"
        )

    protein_calories = protein * 4
    fat_calories = fat * 9

    carbohydrate_calories = (
        calories
        - protein_calories
        - fat_calories
    )

    carbohydrates = max(
        carbohydrate_calories / 4,
        0,
    )

    return {
        "calories": round(calories),
        "protein": round(protein),
        "carbs": round(carbohydrates),
        "fat": round(fat),
        "note": (
            "This is an educational estimate, "
            "not medical or dietetic advice."
        ),
    }


# ============================================================
# GOAL PROGRESS
# ============================================================


def calculate_goal_progress(
    current_weight: float,
    target_weight: float,
    starting_weight: float,
) -> float:
    """
    Calculate progress from starting weight toward
    target weight.

    This works for both weight-loss and
    weight-gain goals.
    """

    if current_weight <= 0:
        raise ValueError(
            "current_weight must be greater than zero"
        )

    if target_weight <= 0:
        raise ValueError(
            "target_weight must be greater than zero"
        )

    if starting_weight <= 0:
        raise ValueError(
            "starting_weight must be greater than zero"
        )

    total_required_change = (
        target_weight - starting_weight
    )

    completed_change = (
        current_weight - starting_weight
    )

    if total_required_change == 0:
        return 100.0

    progress = (
        completed_change
        / total_required_change
    ) * 100

    return round(
        min(
            max(progress, 0),
            100,
        ),
        2,
    )


# ============================================================
# PROGRESS INSIGHTS
# ============================================================


def generate_insights(
    weight_change: float,
    goal_progress: float,
    has_goal: bool,
    total_entries: int,
) -> list:
    """
    Convert progress statistics into readable,
    deterministic coaching messages.
    """

    insights = []

    if total_entries <= 0:
        return [
            (
                "Record your first weight entry "
                "to begin tracking progress."
            )
        ]

    if total_entries == 1:
        insights.append(
            (
                "Add another weight entry later "
                "to measure change."
            )
        )

    elif weight_change < 0:
        insights.append(
            (
                "Your recorded weight decreased "
                f"by {abs(weight_change):.2f} kg."
            )
        )

    elif weight_change > 0:
        insights.append(
            (
                "Your recorded weight increased "
                f"by {weight_change:.2f} kg."
            )
        )

    else:
        insights.append(
            (
                "Your recorded weight has not changed."
            )
        )

    if not has_goal:
        insights.append(
            (
                "Set a target weight to calculate "
                "goal progress."
            )
        )

    elif goal_progress >= 100:
        insights.append(
            (
                "You reached your recorded target "
                "weight."
            )
        )

    elif goal_progress >= 80:
        insights.append(
            (
                "You are very close to your "
                "recorded goal."
            )
        )

    elif goal_progress >= 50:
        insights.append(
            (
                "You are at least halfway toward "
                "your recorded goal."
            )
        )

    elif goal_progress > 0:
        insights.append(
            (
                "You have started moving toward "
                "your recorded goal."
            )
        )

    else:
        insights.append(
            (
                "No measurable progress toward "
                "the recorded goal yet."
            )
        )

    if total_entries >= 2:
        insights.append(
            (
                "Use trends over several weeks "
                "rather than judging progress "
                "from one measurement."
            )
        )

    insights.append(
        (
            "Fitness estimates are educational "
            "and do not replace qualified medical "
            "or nutrition care."
        )
    )

    return insights