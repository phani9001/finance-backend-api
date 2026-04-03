# Finance Data Processing and Access Control Backend

This is a FastAPI-based backend for managing financial records with user roles and access control.

## Features

- User management with roles (viewer, analyst, admin)
- Financial records CRUD with filtering
- Dashboard summaries (income, expenses, balance, category totals, recent activity)
- JWT-based authentication
- Role-based access control

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite database
- JWT for authentication

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

3. Initialize database with sample users:
   ```bash
   python init_db.py
   ```

## API Documentation

Once running, visit `http://127.0.0.1:8000/docs` for interactive API docs.

## Users

- Admin: username `admin`, password `adminpass`
- Analyst: username `analyst`, password `analystpass`
- Viewer: username `viewer`, password `viewerpass`

## Assumptions

- Passwords are stored in plain text for simplicity (in production, use hashing)
- SQLite is used for simplicity; can be replaced with PostgreSQL
- All users can view their own dashboard summaries
- Admins can manage all users and records
- Analysts can create/update/delete their own records
- Viewers can only view their own records and summaries

## API Endpoints

### Authentication
- `POST /auth/token` - Login

### Users (Admin only)
- `GET /users` - List users
- `POST /users` - Create user
- `PUT /users/{user_id}` - Update user
- `DELETE /users/{user_id}` - Delete user
- `GET /users/me` - Get current user

### Records
- `GET /records` - List records (filtered by user role)
- `POST /records` - Create record
- `GET /records/{record_id}` - Get record
- `PUT /records/{record_id}` - Update record
- `DELETE /records/{record_id}` - Delete record

### Dashboard
- `GET /dashboard/summary` - Get summary data

## Validation and Error Handling

- Input validation using Pydantic
- HTTP status codes for errors (400, 401, 403, 404)
- Descriptive error messages

## Database Schema

- Users: id, username, email, hashed_password, role, is_active
- FinancialRecords: id, user_id, amount, type, category, date, notes