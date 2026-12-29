# FastAPI User Authentication API

A Python backend project implementing user registration and login APIs using FastAPI, SQLite, and password hashing.

This application serves as the backend for a separate Python Pytest API automation framework.

## Technologies Used

- Python 3.11
- FastAPI
- Pydantic
- SQLite
- Passlib and bcrypt
- Uvicorn
- Python Logging

## Features

### User Registration

Endpoint: `POST /signup`

Supports:
- User registration
- Email validation
- Password length validation
- Duplicate email handling
- Secure password hashing
- SQLite database storage

### User Login

Endpoint: `POST /login`

Supports:
- Email and password authentication
- Password hash verification
- Invalid credentials handling
- User information retrieval

## Database

SQLite stores registered user information.

The users table contains:

- id
- name
- email
- password (hashed)

The database file is generated locally and excluded from Git.

## Application Logging

The application implements structured JSON logging.

Each API request generates a log containing:

- Timestamp
- Request ID
- HTTP method
- Endpoint
- Status code
- Processing duration

The request ID is also returned through the `X-Request-ID` response header.

Application logs are written to `application.log`.

## Installation

Install the required Python packages:

```bash
python -m pip install fastapi uvicorn email-validator "passlib[bcrypt]"
```

## Running the Application

```bash
python -m uvicorn main:app --reload
```

The API runs locally at:

http://127.0.0.1:8000

## API Documentation

FastAPI provides interactive API documentation at:

http://127.0.0.1:8000/docs

## API Automation

This backend is tested using a separate Pytest automation framework.

Automation repository:

https://github.com/ajiz2004/own-api-automation

## Project Purpose

This project was developed to practice backend API development, database integration, authentication validation, structured logging, and automated API testing.