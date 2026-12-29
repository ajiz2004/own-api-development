import logging
import json
import time
import uuid
import sqlite3
from pathlib import Path
from contextlib import closing
from datetime import datetime, timezone

from fastapi import Request,FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field
from passlib.context import CryptContext


app = FastAPI()
# Application logging configuration

LOG_PATH = Path(__file__).resolve().parent / "application.log"

logger = logging.getLogger("api_application")

logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    file_handler = logging.FileHandler(
        LOG_PATH,
        encoding="utf-8"
    )

    file_handler.setFormatter(
        logging.Formatter("%(message)s")
    )

    logger.addHandler(file_handler)
@app.middleware("http")
async def log_api_requests(request: Request, call_next):

    request_id = uuid.uuid4().hex

    start_time = time.perf_counter()

    try:
        response = await call_next(request)

        status_code = response.status_code

    except Exception:

        status_code = 500

        raise

    finally:

        duration_ms = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        log_entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "request_id": request_id,
            "method": request.method,
            "endpoint": request.url.path,
            "status_code": status_code,
            "duration_ms": duration_ms
        }

        logger.info(json.dumps(log_entry))

    response.headers["X-Request-ID"] = request_id

    return response
# Database file location
DB_PATH = Path(__file__).resolve().parent / "users.db"

# Password hashing
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


# Create database table
def create_database():

    with closing(sqlite3.connect(DB_PATH)) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        """)

        connection.commit()


create_database()


# Signup request model
class SignupRequest(BaseModel):

    name: str = Field(min_length=2, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8)


# Login request model
class LoginRequest(BaseModel):

    email: EmailStr
    password: str = Field(min_length=8)


# Signup API
@app.post("/signup", status_code=201)
def signup(request: SignupRequest):

    email = str(request.email).casefold()

    hashed_password = pwd_context.hash(
        request.password
    )

    with closing(sqlite3.connect(DB_PATH)) as connection:

        try:

            cursor = connection.execute(
                """
                INSERT INTO users (name, email, password)
                VALUES (?, ?, ?)
                """,
                (
                    request.name,
                    email,
                    hashed_password
                )
            )

            connection.commit()

        except sqlite3.IntegrityError:

            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

        user_id = cursor.lastrowid

    return {
        "message": "User registered successfully",
        "user": {
            "id": user_id,
            "name": request.name,
            "email": email
        }
    }


# Login API
@app.post("/login")
def login(request: LoginRequest):

    email = str(request.email).casefold()

    with closing(sqlite3.connect(DB_PATH)) as connection:

        connection.row_factory = sqlite3.Row

        user = connection.execute(
            """
            SELECT id, name, email, password
            FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

    if user is None:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not pwd_context.verify(
        request.password,
        user["password"]
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return {
        "message": "Login successful",
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"]
        }
    }