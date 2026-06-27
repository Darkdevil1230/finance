from pydantic import BaseModel, EmailStr
from enum import Enum


class UserRole(str, Enum):
    viewer = "viewer"
    analyst = "analyst"
    admin = "admin"


class UserStatus(str, Enum):
    active = "active"
    inactive = "inactive"


# 📥 Input (Create User)
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: UserRole


# 📤 Output (Response)
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: UserRole
    status: UserStatus

    class Config:
        from_attributes = True