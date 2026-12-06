Project Setup
How to Run
Technology Stack

Features
FastAPI backend
Swagger documentation
Fitness profile endpoint
Input validation using Pydantic
/
I implemented a fitness profile API using FastAPI and Pydantic. The API validates user fitness data such as age, weight, and height before it enters the application, preventing invalid data from affecting future calculations./

I implemented a reusable Fitness Metrics Engine that calculates BMI from validated user profile data and classifies users into standard BMI categories. The business logic was separated from API routes to improve maintainability and scalability.


## Features

- Profile Validation
- BMI Calculator
- BMR Calculator
- TDEE Calculator
- Goal-Based Calories

I built a calorie recommendation engine using the Mifflin-St Jeor equation for BMR and activity-based TDEE calculations. The API provides personalized calorie targets for fat loss, maintenance, and muscle gain while keeping business logic separated from API routes.

## Fitness Coaching Features

- BMI calculator
- Calorie calculator
- Workout recommendation engine

I built a rule-based workout recommendation engine that generates personalized workout plans based on user fitness goals. The system is modular, testable, and prepared for future AI-driven personalization.

Database
SQLite
SQLAlchemy ORM
Persistent user storage

User Management
Create user
Get all users
Get user by ID
Update user
Delete user

I implemented full RESTful CRUD functionality using FastAPI, SQLAlchemy, and SQLite. The API supports creating, retrieving, updating, and deleting fitness users while handling invalid requests through appropriate HTTP status codes.

I designed a weight-tracking subsystem using FastAPI, SQLAlchemy, and JWT authentication. Users can store historical weight measurements linked to their accounts and retrieve their weight history for future analytics and visualization features.

Analytics
Weight history
Weight change
Progress dashboard

## Analytics

- Weight history
- Weight change
- Progress dashboard

I implemented a dashboard analytics API that calculates fitness progress from historical weight records. The application transforms raw measurements into actionable metrics such as weight change and overall progress, while keeping analytics logic isolated within a service layer.


