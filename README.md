# Sign Up API – FastAPI

## Overview
A REST API developed using Python and FastAPI to handle user registration. This project was created for learning and practicing API development and testing.

## Tech Stack
- Python 3.11
- FastAPI
- Pydantic
- Passlib
- Uvicorn

## API Details

| Method | Endpoint | Description |
|---|---|---|
| POST | `/signup` | Register a new user |

### Request Body
```json
{
  "name": "Test User",
  "email": "testuser@example.com",
  "password": "Test@12345"
}
```

### Successful Response – 201
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "name": "Test User",
    "email": "testuser@example.com"
  }
}
```

## Validations
- Name must contain between 2 and 50 characters.
- Email must have a valid email format.
- Password must contain at least 8 characters.
- Duplicate email registration is not allowed.
- Passwords are hashed before being stored.
- Password is not exposed in the API response.

## Installation and Execution

Install dependencies:

```bash
python -m pip install fastapi uvicorn "pydantic[email]" "passlib[bcrypt]"
```

Start the API:

```bash
python -m uvicorn main:app --reload
```

API Base URL:
`http://127.0.0.1:8000`

Swagger Documentation:
`http://127.0.0.1:8000/docs`

## Notes
- User data is stored temporarily in an in-memory list.
- Data is cleared whenever the server restarts.
- This is a practice project and is not intended for production use.

## Purpose
To understand REST API development, request validation, HTTP status codes, duplicate data handling, and password hashing using FastAPI.
