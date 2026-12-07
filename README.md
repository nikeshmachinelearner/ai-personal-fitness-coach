<div align="center">

# 🏋️ AI Personal Fitness Coach

### A secure, intelligent fitness coaching backend built with Python and FastAPI

Personalized fitness estimates • Goal tracking • Progress analytics • AI coaching • Conversation memory

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-Authentication-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)

</div>

---

## 📌 Project Overview

**AI Personal Fitness Coach** is a modular backend application that combines fitness calculations, personal progress tracking, secure authentication, goal management, deterministic insights, and an AI coaching interface.

The application allows users to:

- Register and log in securely
- Create and update a fitness profile
- Calculate BMI, BMR, TDEE, and calorie targets
- Generate goal-based workout plans
- Generate calorie and macronutrient estimates
- Record weight measurements
- Create a target-weight goal
- Track percentage progress toward that goal
- View a personalized analytics dashboard
- Receive rule-based progress insights
- Chat with an AI fitness coach
- Preserve recent conversation memory

> **Current milestone:** Backend implementation through Module 18, Progress Insights Engine.

---

## ✨ Core Features

### 🔐 Authentication and User Security

- Email-based user registration
- Password hashing with Passlib and bcrypt
- JWT access-token generation
- JWT-protected endpoints
- Authenticated current-user lookup
- User-specific data isolation
- Password hashes excluded from API responses

### 📐 Fitness Metrics

- Body Mass Index, BMI
- BMI screening category
- Basal Metabolic Rate, BMR
- Total Daily Energy Expenditure, TDEE
- Goal-adjusted calorie estimate
- Input validation and unsupported-value handling

### 🏃 Workout Recommendations

Rule-based workout recommendations for:

- Fat loss
- Muscle gain
- Weight maintenance

Each plan includes:

- Suggested days per week
- Cardio duration
- Strength-training indicator
- Primary training focus

### 🥗 Nutrition Recommendations

Educational estimates for:

- Daily calories
- Protein
- Carbohydrates
- Fat

Nutrition calculations use:

- Body weight
- Estimated TDEE
- Selected fitness goal

### ⚖️ Weight Tracking

- Record weight measurements
- Store timestamped history
- Retrieve measurements in chronological order
- Update the user's current weight
- Prevent access to another user's records

### 🎯 Goal Management

- Create a target-weight goal
- Update an existing goal
- Retrieve the current goal
- Delete the goal
- Calculate goal progress from 0% to 100%
- Support both weight-loss and weight-gain directions

### 📊 Dashboard and Progress Insights

The dashboard combines:

- Starting weight
- Current weight
- Total weight change
- Number of entries
- Target weight
- Goal progress percentage
- Human-readable progress insights

Example insight response:

```json
{
  "progress": {
    "starting_weight": 80,
    "current_weight": 75,
    "weight_change": -5,
    "total_entries": 2,
    "target_weight": 70,
    "goal_progress": 50
  },
  "insights": [
    "Your recorded weight decreased by 5.00 kg.",
    "You are at least halfway toward your recorded goal.",
    "Use trends over several weeks rather than judging progress from one measurement."
  ]
}
```

### 🤖 AI Fitness Coach

- Authenticated coaching endpoint
- User profile context
- Recent conversation context
- Stored user and coach messages
- Conversation-history endpoint
- Provider logic isolated in `ai_service.py`

> The AI provider depends on the current `ai_service.py` configuration. If a placeholder provider is active, replace it with a configured model provider before claiming live LLM functionality.

---

## 🧭 Development Milestones

| Module | Feature | Status |
|---:|---|:---:|
| 1 | FastAPI project setup | ✅ |
| 2 | Pydantic profile validation | ✅ |
| 3 | BMI calculator | ✅ |
| 4 | BMR, TDEE, and calorie engine | ✅ |
| 5 | Workout recommendation engine | ✅ |
| 6 | SQLite and SQLAlchemy integration | ✅ |
| 7 | User CRUD operations | ✅ |
| 8 | User registration and password hashing | ✅ |
| 9 | JWT login | ✅ |
| 10 | Protected routes and current user | ✅ |
| 11 | Weight-history tracking | ✅ |
| 12 | Progress dashboard | ✅ |
| 13 | Nutrition recommendation engine | ✅ |
| 14 | AI coach service architecture | ✅ |
| 15 | Conversation memory | ✅ |
| 16 | Configurable model integration layer | ✅ |
| 17 | Goal management | ✅ |
| 18 | Progress Insights Engine | ✅ |

> A module should be considered verified only after its syntax, imports, database behavior, API responses, and authorization checks pass locally.

---

## 🏗️ System Architecture

```text
                    ┌──────────────────────────┐
                    │   Swagger / API Client   │
                    └─────────────┬────────────┘
                                  │
                                  ▼
                    ┌──────────────────────────┐
                    │        FastAPI API       │
                    │        app/main.py       │
                    └───────┬────────┬─────────┘
                            │        │
              ┌─────────────┘        └──────────────┐
              ▼                                     ▼
    ┌───────────────────┐                ┌───────────────────┐
    │  JWT Authentication│                │ Pydantic Schemas  │
    │     app/auth.py    │                │   app/models.py   │
    └───────────────────┘                └───────────────────┘
              │                                     │
              └──────────────────┬──────────────────┘
                                 ▼
                    ┌──────────────────────────┐
                    │     Business Services    │
                    │     app/services.py      │
                    ├──────────────────────────┤
                    │ BMI / BMR / TDEE         │
                    │ Workout recommendations  │
                    │ Nutrition estimates      │
                    │ Goal progress            │
                    │ Progress insights        │
                    └─────────────┬────────────┘
                                  │
                    ┌─────────────▼────────────┐
                    │      SQLAlchemy ORM      │
                    │    app/db_models.py      │
                    └─────────────┬────────────┘
                                  │
                    ┌─────────────▼────────────┐
                    │         SQLite           │
                    │       fitness.db         │
                    └──────────────────────────┘

                    ┌──────────────────────────┐
                    │    AI Service Layer      │
                    │    app/ai_service.py     │
                    ├──────────────────────────┤
                    │ Profile context          │
                    │ Recent chat history      │
                    │ Model-provider boundary  │
                    └──────────────────────────┘
```

---

## 🗂️ Project Structure

```text
ai-personal-fitness-coach/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── db_models.py
│   ├── database.py
│   ├── auth.py
│   ├── services.py
│   └── ai_service.py
│
├── .env
├── .gitignore
├── README.md
├── requirements.txt
└── fitness.db
```

### File Responsibilities

| File | Responsibility |
|---|---|
| `app/main.py` | FastAPI routes, dependencies, request flow, and HTTP errors |
| `app/models.py` | Pydantic request schemas and validation |
| `app/db_models.py` | SQLAlchemy database-table definitions |
| `app/database.py` | Database engine and session management |
| `app/auth.py` | Password hashing and JWT operations |
| `app/services.py` | Fitness calculations, summaries, and deterministic insights |
| `app/ai_service.py` | AI prompting, provider calls, and conversation context |
| `.env` | Local secrets and configuration, never committed |
| `fitness.db` | Local SQLite data, never committed |

---

## 🗄️ Database Design

### `users`

Stores:

- Identity and email
- Password hash
- Age and gender input
- Height and current weight
- Activity level
- Fitness goal
- Creation timestamp

### `weight_entries`

Stores:

- User ID
- Weight
- Recording timestamp

Relationship:

```text
One user → many weight entries
```

### `goals`

Stores:

- User ID
- Target weight
- Creation timestamp

Relationship:

```text
One user → one active target-weight goal
```

### `chat_history`

Stores:

- User ID
- User message
- Coach response
- Creation timestamp

Relationship:

```text
One user → many conversations
```

---

## 🔌 API Endpoints

### General Fitness

| Method | Endpoint | Authentication | Purpose |
|---|---|:---:|---|
| `GET` | `/` | No | API status |
| `POST` | `/profile` | No | Validate a fitness profile |
| `POST` | `/bmi` | No | Calculate BMI |
| `POST` | `/calories` | No | Estimate BMR, TDEE, and calories |
| `POST` | `/workout-plan` | No | Generate a workout recommendation |
| `POST` | `/nutrition` | No | Generate nutrition estimates |

### Authentication and Profile

| Method | Endpoint | Authentication | Purpose |
|---|---|:---:|---|
| `POST` | `/register` | No | Create an account |
| `POST` | `/login` | No | Receive a JWT |
| `GET` | `/me` | Yes | Retrieve authenticated profile |
| `PUT` | `/me` | Yes | Update authenticated profile |
| `DELETE` | `/me` | Yes | Delete account and related records |

### Weight and Goal Tracking

| Method | Endpoint | Authentication | Purpose |
|---|---|:---:|---|
| `POST` | `/weight` | Yes | Record a weight entry |
| `GET` | `/weight-history` | Yes | Retrieve weight history |
| `POST` | `/goal` | Yes | Create or update a goal |
| `GET` | `/goal` | Yes | Retrieve the goal |
| `DELETE` | `/goal` | Yes | Delete the goal |

### Analytics and Insights

| Method | Endpoint | Authentication | Purpose |
|---|---|:---:|---|
| `GET` | `/dashboard` | Yes | Retrieve dashboard analytics |
| `GET` | `/insights` | Yes | Retrieve deterministic progress insights |

### AI Coach

| Method | Endpoint | Authentication | Purpose |
|---|---|:---:|---|
| `POST` | `/coach/chat` | Yes | Ask the fitness coach |
| `GET` | `/coach/history` | Yes | Retrieve conversation history |

---

## 🚀 Getting Started

### Prerequisites

Recommended local environment:

- macOS, Linux, or Windows
- Python 3.12
- VS Code
- Git
- A terminal

Python 3.12 is recommended for broad compatibility with the current authentication and database packages.

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd ai-personal-fitness-coach
```

Replace `YOUR_REPOSITORY_URL` with the actual GitHub repository URL.

### 2. Create a virtual environment

#### macOS or Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Windows PowerShell

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create local environment variables

Create `.env` in the project root:

```env
SECRET_KEY=replace_with_a_long_random_secret
OPENAI_API_KEY=replace_with_your_provider_key
```

The AI key is required only when `ai_service.py` uses a live hosted model.

Generate a development JWT secret with Python:

```bash
python3 -c "import secrets; print(secrets.token_urlsafe(64))"
```

### 5. Start the server

```bash
uvicorn app.main:app --reload
```

### 6. Open API documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Alternative ReDoc documentation:

```text
http://127.0.0.1:8000/redoc
```

---

## 🧪 Recommended Demo Workflow

### 1. Register

```http
POST /register
```

```json
{
  "name": "Demo User",
  "email": "demo@example.com",
  "password": "StrongPassword123",
  "gender": "male",
  "age": 25,
  "weight": 80,
  "height": 175,
  "activity_level": "moderate",
  "goal": "fat_loss"
}
```

### 2. Log in

```http
POST /login
```

```json
{
  "email": "demo@example.com",
  "password": "StrongPassword123"
}
```

Copy the returned `access_token`.

### 3. WT token.

### 4. Record the starting weight

```http
POST /weight
```

```json
{
  "weight": 80
}
```

### 5. Create a target

```http
POST /goal
```

```json
{
  "target_weight": 70
}
```

### 6. Record another measurement

```http
POST /weight
```

```json
{
  "weight": 75
}
```

### 7. View progress

```http
GET /dashboard
```

Expected progress:

```text
Starting weight: 80 kg
Current weight: 75 kg
Target weight: 70 kg
Goal progress: 50%
```

### 8. Ask the coach

```http
POST /coach/chat
```

```json
{
  "message": "How can I remain consistent with my current goal?"
}
```

### 9. Review memory

```http
GET /coach/history
```

---

## 🧮 Calculation Examples

### BMI

```text
BMI = weight in kg ÷ height in metres²
```

For 70 kg and 175 cm:

```text
BMI = 70 ÷ 1.75²
BMI ≈ 22.86
```

### Goal Progress

For:

```text
Starting weight = 80 kg
Current weight  = 75 kg
Target weight   = 70 kg
```

Calculation:

```text
Completed change = 75 - 80 = -5
Required change  = 70 - 80 = -10

Progress = -5 ÷ -10 × 100
Progress = 50%
```

The calculation is clamped between `0%` and `100%`.

---

## 🔒 Security and Privacy

Implemented:

- Password hashing
- JWT bearer authentication
- User-specific database filtering
- Password hashes excluded from responses
- Database rollbacks on failed transactions
- Secrets loaded through environment variables
- Personal endpoints protected by authentication

Never commit:

```text
.env
fitness.db
venv/
API keys
JWT secrets
Real user fitness data
Private documents
```

Recommended `.gitignore` entries:

```gitignore
.env
fitness.db
venv/
.venv/
__pycache__/
*.pyc
.DS_Store
.pytest_cache/
.vscode/
```

---

## ⚠️ Safety and Scope

This application provides **educational estimates and general fitness guidance**.

It does not replace:

- Medical diagnosis or treatment
- A licensed healthcare professional
- A registered dietitian
- A qualified physiotherapist
- A certified trainer who understands the user's individual circumstances

BMI, BMR, TDEE, calorie, and macronutrient outputs are estimates. They may not appropriately represent pregnancy, adolescence, older age, disability, medication effects, metabolic conditions, eating disorders, highly muscular body composition, injury, or other individual circumstances.

Seek qualified professional evaluation for:

- Chest pain
- Fainting or severe dizziness
- Breathing difficulty
- Suspected injury
- Severe or persistent pain
- Rapid unexplained weight change
- Eating-disorder concerns
- Aggressive weight-loss plans

---

## 🧪 Current Verification Status

The backend is implemented through Module 18, but production readiness requires more evidence.

Current limitations:

- Automated tests are not yet included
- Alembic database migrations are not yet configured
- SQLite is intended for local development
- Role-based authorization is not implemented
- Refresh tokens and token revocation are not implemented
- Rate limiting is not implemented
- AI outputs are not yet grounded through RAG citations
- A web frontend is not yet included
- Deployment and CI/CD are not yet configured

The project should not be described as production-ready until these areas are addressed.

---

## 🛣️ Roadmap

### Next Engineering Milestones

- [ ] Module 19: Workout History Tracking
- [ ] Module 20: Nutrition Logging
- [ ] Module 21: Chart-ready Analytics API
- [ ] Module 22: Advanced Context-Aware Coach
- [ ] Module 23: Evidence-Grounded RAG
- [ ] Module 24: Pytest Unit and API Tests
- [ ] Alembic database migrations
- [ ] PostgreSQL production database
- [ ] React and TypeScript frontend
- [ ] Docker containerization
- [ ] GitHub Actions CI
- [ ] Cloud deployment
- [ ] Logging, monitoring, and rate limiting

---

## 💡 Engineering Decisions

### Why FastAPI?

FastAPI provides:

- Python type-hint integration
- Automatic OpenAPI documentation
- Request validation through Pydantic
- Dependency injection for authentication and database sessions
- A clean foundation for AI-backed APIs

### Why deterministic rules for fitness metrics?

BMI, BMR, TDEE, goal progress, and summaries are numerical problems. Python functions are cheaper, faster, more explainable, and easier to test than an LLM for these tasks.

### Why use an LLM only for coaching language?

A language model is better suited to:

- Explaining recommendations
- Conversational interaction
- Rephrasing technical results
- Supporting motivation and reflection

It should not replace validated calculations or qualified professional judgment.

### Why separate Pydantic and SQLAlchemy models?

- Pydantic models validate API requests.
- SQLAlchemy models define persistent database tables.

Separating them makes responsibilities clearer and reduces accidental coupling.

### Why store limited recent chat history?

A bounded context limits:

- Token usage
- API cost
- Response latency
- Unnecessary exposure of older personal data

Long-term memory can later use explicit summaries and retention controls.

---

## 🎯 Portfolio Value

This project demonstrates practical experience with:

- Python backend engineering
- REST API design
- FastAPI dependency injection
- Pydantic validation
- SQLAlchemy ORM
- Relational database design
- Password hashing
- JWT authentication
- User-level data isolation
- Deterministic fitness calculations
- Analytics and insight generation
- AI-service abstraction
- Conversation-memory persistence
- Error handling and transaction rollback
- Safety-conscious AI product design

---

## 🗣️ Interview Summary

> I designed and built a modular AI Personal Fitness Coach backend using FastAPI, Pydantic, SQLAlchemy, SQLite, and JWT authentication. The application separates deterministic fitness calculations from conversational AI, stores user-specific weight, goal, and conversation data, and converts progress statistics into understandable insights. I also implemented request validation, transaction rollback, protected routes, and privacy-aware data filtering. The next engineering priorities are automated testing, Alembic migrations, PostgreSQL, a React frontend, Docker, and CI/CD.

---

## 🤝 Contributing

This is currently a learning and portfolio project.

To contribute:

1. Create a feature branch.
2. Keep changes focused on one feature.
3. Add or update tests.
4. Avoid committing secrets or personal data.
5. Update the documentation.
6. Open a pull request describing the change and verification evidence.

Example:

```bash
git checkout -b feature/workout-history
git add .
git commit -m "Add authenticated workout history"
git push -u origin feature/workout-history
```

---

## 👤 Author

**Nikesh Adhikari**

Student and aspiring AI engineer based in Kathmandu, Nepal.

Primary interests:

- Applied artificial intelligence
- Backend engineering
- Responsible AI
- Conversational systems
- Human-centered AI products

---

## 📄 License

No license has been selected yet.

Until a license file is added, the repository remains under default copyright protection. Add a recognized license such as MIT only after deciding how others may use, modify, and redistribute the project.

---

<div align="center">

### Built step by step with Python, FastAPI, data engineering, and responsible AI principles.

⭐ If this project helps your learning, consider starring the repository.

</div>