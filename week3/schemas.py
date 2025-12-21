"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


# ================= User Schemas =================

class UserBase(BaseModel):
    """Base schema for user data"""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=100)
    full_name: Optional[str] = None


class UserCreate(UserBase):
    """Schema for user registration request"""
    password: str = Field(..., min_length=6, max_length=100)


class UserResponse(UserBase):
    """Schema for user response (excludes password)"""
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ================= Auth Schemas =================

class LoginRequest(BaseModel):
    """Schema for login request"""
    username: str  # Can be username or email
    password: str


class Token(BaseModel):
    """Schema for JWT token response"""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema for token payload data"""
    username: Optional[str] = None
    user_id: Optional[int] = None


# ================= Response Schemas =================

class MessageResponse(BaseModel):
    """Generic message response"""
    message: str
    success: bool = True

