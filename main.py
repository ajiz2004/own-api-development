
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field
from passlib.context import CryptContext

app = FastAPI()

# Password hashing
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# Temporary user storage
users = []

# Request validation model
class SignupRequest(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8)


@app.post("/signup", status_code=201)
def signup(request: SignupRequest):

    # Check duplicate email
    for user in users:
        if user["email"] == request.email:
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

    # Hash password
    hashed_password = pwd_context.hash(request.password)

    # Create user
    new_user = {
        "id": len(users) + 1,
        "name": request.name,
        "email": str(request.email),
        "password": hashed_password
    }

    users.append(new_user)

    return {
        "message": "User registered successfully",
        "user": {
            "id": new_user["id"],
            "name": new_user["name"],
            "email": new_user["email"]
        }
    }
# Login request model
class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


@app.post("/login")
def login(request: LoginRequest):

    # Find user by email
    for user in users:
        if user["email"] == request.email:

            # Verify password
            if pwd_context.verify(request.password, user["password"]):

                return {
                    "message": "Login successful",
                    "user": {
                        "id": user["id"],
                        "name": user["name"],
                        "email": user["email"]
                    }
                }

            else:
                raise HTTPException(
                    status_code=404,
                    detail="Incorrect password"
                )

    raise HTTPException(
        status_code=401,
        detail="Invalid email or password"
    )