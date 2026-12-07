from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()


# Pydantic schema enforces types, valid email format, and age >= 18 automatically (returns 422 on failure)
class UserCreate(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr
    age: int = Field(..., ge=18, description="User must be at least 18 years old")


class UserResponse(BaseModel):
    message: str
    user: UserCreate


@app.post("/users", response_model=UserResponse, status_code=201)
def create_user(payload: UserCreate):
    return {"message": "User created successfully", "user": payload}
    # Time Complexity: O(1) -> Constant-time validation and object construction for fixed fields.
    # Space Complexity: O(1) -> Stores a single request/response model instance.