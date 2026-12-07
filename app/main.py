from fastapi import (
    Depends,
    FastAPI,
    HTTPException,
    status,
)
from fastapi.security import (
    HTTPAuthorizationCredentials,
    HTTPBearer,
)
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.ai_service import (
    ask_coach,
    build_conversation_context,
)
from app.auth import (
    create_access_token,
    hash_password,
    verify_password,
    verify_token,
)
from app.database import engine, get_db
from app.db_models import (
    Base,
    ChatHistory,
    Goal,
    User,
    WeightEntry,
)
from app.models import (
    ChatMessage,
    FitnessProfile,
    GoalCreate,
    UserLogin,
    UserRegister,
    WeightEntryCreate,
)
from app.services import (
    bmi_category,
    calculate_bmi,
    calculate_bmr,
    calculate_goal_progress,
    calculate_progress_stats,
    calculate_tdee,
    calorie_goal,
    generate_insights,
    generate_workout_plan,
    nutrition_recommendation,
)


# Create database tables that do not already exist.
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="AI Personal Fitness Coach",
    version="0.18.0",
    description=(
        "An educational fitness tracking and coaching API. "
        "It does not replace professional medical, nutrition, "
        "or exercise care."
    ),
)


security = HTTPBearer(auto_error=False)


# ============================================================
# HELPER FUNCTIONS
# ============================================================


def public_user_data(user: User) -> dict:
    """
    Return user information without exposing the password hash.
    """

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "gender": user.gender,
        "age": user.age,
        "weight": user.weight,
        "height": user.height,
        "activity_level": user.activity_level,
        "goal": user.goal,
        "created_at": user.created_at,
    }


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(
        security
    ),
    db: Session = Depends(get_db),
):
    """
    Validate the JWT and return the authenticated database user.
    """

    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required",
            headers={
                "WWW-Authenticate": "Bearer"
            },
        )

    token = credentials.credentials
    payload = verify_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={
                "WWW-Authenticate": "Bearer"
            },
        )

    user_id_value = payload.get("sub")

    try:
        user_id = int(user_id_value)

    except (TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token contains an invalid user ID",
            headers={
                "WWW-Authenticate": "Bearer"
            },
        )

    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authenticated user was not found",
            headers={
                "WWW-Authenticate": "Bearer"
            },
        )

    return user


# ============================================================
# ROOT AND PROFILE
# ============================================================


@app.get("/")
def root():
    return {
        "project": "AI Personal Fitness Coach",
        "version": "0.18.0",
        "status": "running",
    }


@app.post("/profile")
def create_profile(
    profile: FitnessProfile,
):
    return {
        "status": "success",
        "profile": profile.model_dump(),
    }


# ============================================================
# BMI, CALORIES AND WORKOUT PLAN
# ============================================================


@app.post("/bmi")
def calculate_user_bmi(
    profile: FitnessProfile,
):
    bmi = calculate_bmi(
        profile.weight,
        profile.height,
    )

    category = bmi_category(bmi)

    return {
        "name": profile.name,
        "bmi": bmi,
        "category": category,
        "note": (
            "BMI is a screening estimate and does not "
            "directly measure body composition."
        ),
    }


@app.post("/calories")
def calorie_calculator(
    profile: FitnessProfile,
):
    try:
        bmr = calculate_bmr(
            profile.weight,
            profile.height,
            profile.age,
            profile.gender,
        )

        tdee = calculate_tdee(
            bmr,
            profile.activity_level,
        )

        target = calorie_goal(
            tdee,
            profile.goal,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error),
        )

    return {
        "name": profile.name,
        "bmr": bmr,
        "tdee": tdee,
        "goal": profile.goal,
        "recommended_calories": target,
        "note": (
            "These values are educational estimates."
        ),
    }


@app.post("/workout-plan")
def workout_plan(
    profile: FitnessProfile,
):
    try:
        plan = generate_workout_plan(
            profile.goal
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error),
        )

    return {
        "name": profile.name,
        "goal": profile.goal,
        "workout_plan": plan,
        "note": (
            "Stop exercise and seek qualified care for "
            "severe pain, injury, or concerning symptoms."
        ),
    }


# ============================================================
# REGISTRATION AND LOGIN
# ============================================================


@app.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    user_data: UserRegister,
    db: Session = Depends(get_db),
):
    normalized_email = str(
        user_data.email
    ).strip().lower()

    existing_user = (
        db.query(User)
        .filter(User.email == normalized_email)
        .first()
    )

    if existing_user is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    user = User(
        name=user_data.name.strip(),
        email=normalized_email,
        password=hash_password(
            user_data.password
        ),
        gender=user_data.gender.strip().lower(),
        age=user_data.age,
        weight=user_data.weight,
        height=user_data.height,
        activity_level=(
            user_data.activity_level
            .strip()
            .lower()
            .replace(" ", "_")
        ),
        goal=(
            user_data.goal
            .strip()
            .lower()
            .replace(" ", "_")
        ),
    )

    try:
        db.add(user)
        db.commit()
        db.refresh(user)

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not register user",
        )

    return {
        "message": "User registered",
        "user": public_user_data(user),
    }


@app.post("/login")
def login(
    login_data: UserLogin,
    db: Session = Depends(get_db),
):
    normalized_email = str(
        login_data.email
    ).strip().lower()

    user = (
        db.query(User)
        .filter(User.email == normalized_email)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={
                "WWW-Authenticate": "Bearer"
            },
        )

    valid_password = verify_password(
        login_data.password,
        user.password,
    )

    if not valid_password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={
                "WWW-Authenticate": "Bearer"
            },
        )

    token = create_access_token({
        "sub": str(user.id),
        "email": user.email,
    })

    return {
        "access_token": token,
        "token_type": "bearer",
    }


# ============================================================
# AUTHENTICATED USER PROFILE
# ============================================================


@app.get("/me")
def read_current_user(
    current_user: User = Depends(
        get_current_user
    ),
):
    return public_user_data(current_user)


@app.put("/me")
def update_current_user(
    profile: FitnessProfile,
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    current_user.name = profile.name
    current_user.gender = profile.gender
    current_user.age = profile.age
    current_user.weight = profile.weight
    current_user.height = profile.height
    current_user.activity_level = (
        profile.activity_level
        .strip()
        .lower()
        .replace(" ", "_")
    )
    current_user.goal = (
        profile.goal
        .strip()
        .lower()
        .replace(" ", "_")
    )

    try:
        db.commit()
        db.refresh(current_user)

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not update user",
        )

    return {
        "message": "Profile updated",
        "user": public_user_data(
            current_user
        ),
    }


@app.delete("/me")
def delete_current_user(
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    user_id = current_user.id

    try:
        (
            db.query(ChatHistory)
            .filter(
                ChatHistory.user_id == user_id
            )
            .delete(synchronize_session=False)
        )

        (
            db.query(WeightEntry)
            .filter(
                WeightEntry.user_id == user_id
            )
            .delete(synchronize_session=False)
        )

        (
            db.query(Goal)
            .filter(
                Goal.user_id == user_id
            )
            .delete(synchronize_session=False)
        )

        db.delete(current_user)
        db.commit()

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not delete user account",
        )

    return {
        "message": "User account deleted"
    }


# ============================================================
# WEIGHT TRACKING
# ============================================================


@app.post(
    "/weight",
    status_code=status.HTTP_201_CREATED,
)
def add_weight_entry(
    entry: WeightEntryCreate,
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    weight_entry = WeightEntry(
        user_id=current_user.id,
        weight=entry.weight,
    )

    current_user.weight = entry.weight

    try:
        db.add(weight_entry)
        db.commit()
        db.refresh(weight_entry)

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not record weight",
        )

    return {
        "message": "Weight recorded",
        "entry": {
            "id": weight_entry.id,
            "weight": weight_entry.weight,
            "recorded_at": (
                weight_entry.recorded_at
            ),
        },
    }


@app.get("/weight-history")
def get_weight_history(
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    entries = (
        db.query(WeightEntry)
        .filter(
            WeightEntry.user_id
            == current_user.id
        )
        .order_by(
            WeightEntry.recorded_at.asc(),
            WeightEntry.id.asc(),
        )
        .all()
    )

    return [
        {
            "id": entry.id,
            "weight": entry.weight,
            "recorded_at": entry.recorded_at,
        }
        for entry in entries
    ]


# ============================================================
# GOAL MANAGEMENT
# ============================================================


@app.post("/goal")
def create_or_update_goal(
    goal_data: GoalCreate,
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    existing_goal = (
        db.query(Goal)
        .filter(
            Goal.user_id == current_user.id
        )
        .first()
    )

    try:
        if existing_goal is not None:
            existing_goal.target_weight = (
                goal_data.target_weight
            )

            db.commit()
            db.refresh(existing_goal)

            return {
                "message": "Goal updated",
                "goal": {
                    "id": existing_goal.id,
                    "target_weight": (
                        existing_goal.target_weight
                    ),
                },
            }

        new_goal = Goal(
            user_id=current_user.id,
            target_weight=goal_data.target_weight,
        )

        db.add(new_goal)
        db.commit()
        db.refresh(new_goal)

        return {
            "message": "Goal created",
            "goal": {
                "id": new_goal.id,
                "target_weight": (
                    new_goal.target_weight
                ),
            },
        }

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not save goal",
        )


@app.get("/goal")
def get_goal(
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    goal = (
        db.query(Goal)
        .filter(
            Goal.user_id == current_user.id
        )
        .first()
    )

    if goal is None:
        return {
            "goal": None,
            "message": "No goal set",
        }

    return {
        "goal": {
            "id": goal.id,
            "target_weight": goal.target_weight,
        }
    }


@app.delete("/goal")
def delete_goal(
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    goal = (
        db.query(Goal)
        .filter(
            Goal.user_id == current_user.id
        )
        .first()
    )

    if goal is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Goal not found",
        )

    try:
        db.delete(goal)
        db.commit()

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not delete goal",
        )

    return {
        "message": "Goal deleted"
    }


# ============================================================
# DASHBOARD AND PROGRESS INSIGHTS
# ============================================================


@app.get("/dashboard")
def dashboard(
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    entries = (
        db.query(WeightEntry)
        .filter(
            WeightEntry.user_id
            == current_user.id
        )
        .order_by(
            WeightEntry.recorded_at.asc(),
            WeightEntry.id.asc(),
        )
        .all()
    )

    stats = calculate_progress_stats(entries)

    goal = (
        db.query(Goal)
        .filter(
            Goal.user_id == current_user.id
        )
        .first()
    )

    goal_progress = 0.0
    goal_weight = None

    if goal is not None:
        goal_weight = goal.target_weight

    if (
        goal is not None
        and stats["starting_weight"] is not None
        and stats["current_weight"] is not None
    ):
        goal_progress = calculate_goal_progress(
            current_weight=(
                stats["current_weight"]
            ),
            target_weight=goal.target_weight,
            starting_weight=(
                stats["starting_weight"]
            ),
        )

    insights = generate_insights(
        weight_change=stats["weight_change"],
        goal_progress=goal_progress,
        has_goal=goal is not None,
        total_entries=stats["total_entries"],
    )

    return {
        "user": {
            "id": current_user.id,
            "name": current_user.name,
            "fitness_goal": current_user.goal,
        },
        "progress": {
            "starting_weight": (
                stats["starting_weight"]
            ),
            "current_weight": (
                stats["current_weight"]
            ),
            "weight_change": (
                stats["weight_change"]
            ),
            "total_entries": (
                stats["total_entries"]
            ),
            "target_weight": goal_weight,
            "goal_progress": goal_progress,
        },
        "insights": insights,
    }


@app.get("/insights")
def get_progress_insights(
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    entries = (
        db.query(WeightEntry)
        .filter(
            WeightEntry.user_id
            == current_user.id
        )
        .order_by(
            WeightEntry.recorded_at.asc(),
            WeightEntry.id.asc(),
        )
        .all()
    )

    stats = calculate_progress_stats(entries)

    goal = (
        db.query(Goal)
        .filter(
            Goal.user_id == current_user.id
        )
        .first()
    )

    goal_progress = 0.0

    if (
        goal is not None
        and stats["starting_weight"] is not None
        and stats["current_weight"] is not None
    ):
        goal_progress = calculate_goal_progress(
            current_weight=(
                stats["current_weight"]
            ),
            target_weight=goal.target_weight,
            starting_weight=(
                stats["starting_weight"]
            ),
        )

    insights = generate_insights(
        weight_change=stats["weight_change"],
        goal_progress=goal_progress,
        has_goal=goal is not None,
        total_entries=stats["total_entries"],
    )

    return {
        "weight_change": stats["weight_change"],
        "goal_progress": goal_progress,
        "insights": insights,
    }


# ============================================================
# NUTRITION RECOMMENDATION
# ============================================================


@app.post("/nutrition")
def get_nutrition_plan(
    profile: FitnessProfile,
):
    try:
        bmr = calculate_bmr(
            profile.weight,
            profile.height,
            profile.age,
            profile.gender,
        )

        tdee = calculate_tdee(
            bmr,
            profile.activity_level,
        )

        nutrition = nutrition_recommendation(
            profile.weight,
            tdee,
            profile.goal,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error),
        )

    return {
        "name": profile.name,
        "goal": profile.goal,
        "bmr": bmr,
        "tdee": tdee,
        **nutrition,
    }


# ============================================================
# AI COACH AND CONVERSATION MEMORY
# ============================================================


@app.post("/coach/chat")
def coach_chat(
    chat: ChatMessage,
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    newest_history = (
        db.query(ChatHistory)
        .filter(
            ChatHistory.user_id
            == current_user.id
        )
        .order_by(
            ChatHistory.created_at.desc(),
            ChatHistory.id.desc(),
        )
        .limit(5)
        .all()
    )

    context = build_conversation_context(
        newest_history
    )

    profile_context = {
        "name": current_user.name,
        "age": current_user.age,
        "weight": current_user.weight,
        "height": current_user.height,
        "activity_level": (
            current_user.activity_level
        ),
        "goal": current_user.goal,
    }

    try:
        response = ask_coach(
            context=context,
            message=chat.message,
            user_profile=profile_context,
        )

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=(
                "The AI coach is temporarily unavailable"
            ),
        )

    chat_record = ChatHistory(
        user_id=current_user.id,
        user_message=chat.message,
        ai_response=response,
    )

    try:
        db.add(chat_record)
        db.commit()
        db.refresh(chat_record)

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=(
                "The coach responded, but the "
                "conversation could not be saved"
            ),
        )

    return {
        "response": response,
        "memory_entries_used": len(
            newest_history
        ),
        "conversation_id": chat_record.id,
    }


@app.get("/coach/history")
def get_chat_history(
    current_user: User = Depends(
        get_current_user
    ),
    db: Session = Depends(get_db),
):
    history = (
        db.query(ChatHistory)
        .filter(
            ChatHistory.user_id
            == current_user.id
        )
        .order_by(
            ChatHistory.created_at.asc(),
            ChatHistory.id.asc(),
        )
        .all()
    )

    return [
        {
            "id": item.id,
            "user_message": item.user_message,
            "ai_response": item.ai_response,
            "created_at": item.created_at,
        }
        for item in history
    ]