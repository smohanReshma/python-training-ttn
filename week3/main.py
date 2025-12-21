"""
Login Management System
============================================

API Endpoints:
- POST /api/register - Register a new user
- POST /api/login    - Login and get JWT token
- GET  /api/me       - Get current user profile (protected)
"""

from datetime import timedelta
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database import engine, get_db, Base
from models import User
from schemas import (
    UserCreate,
    UserResponse,
    LoginRequest,
    Token,
    MessageResponse
)
from auth import (
    get_password_hash,
    authenticate_user,
    create_access_token,
    get_current_active_user,
    ACCESS_TOKEN_EXPIRE_MINUTES,
    get_user_by_username,
    get_user_by_email
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI application
app = FastAPI(
    title="Login Management API",
    description="FastAPI application with user registration and login functionality",
    version="1.0.0"
)


# ======================= API ENDPOINTS =======================

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint - API health check"""
    return {
        "message": "Welcome to Login Management API",
        "docs": "/docs",
        "endpoints": {
            "register": "POST /api/register",
            "login": "POST /api/login",
            "profile": "GET /api/me"
        }
    }


# ======================= USER REGISTRATION =======================

@app.post(
    "/api/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Authentication"]
)
async def register_user(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user
    
    - **email**: Valid email address (unique)
    - **username**: Username (3-100 characters, unique)
    - **password**: Password (minimum 6 characters)
    - **full_name**: Optional full name
    """
    # Check if email already exists
    existing_email = get_user_by_email(db, user_data.email)
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Check if username already exists
    existing_username = get_user_by_username(db, user_data.username)
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    # Create new user
    hashed_password = get_password_hash(user_data.password)
    new_user = User(
        email=user_data.email,
        username=user_data.username,
        hashed_password=hashed_password,
        full_name=user_data.full_name
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user


# ======================= USER LOGIN =======================

@app.post(
    "/api/login",
    response_model=Token,
    tags=["Authentication"]
)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    Login to get access token
    
    - **username**: Username or email
    - **password**: User password
    
    Returns JWT access token for authenticated requests.
    Use the token in Authorization header: `Bearer <token>`
    """
    user = authenticate_user(db, form_data.username, form_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user account"
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username, "user_id": user.id},
        expires_delta=access_token_expires
    )
    
    return Token(access_token=access_token, token_type="bearer")


# ======================= PROTECTED ENDPOINT =======================

@app.get(
    "/api/me",
    response_model=UserResponse,
    tags=["User"]
)
async def get_current_user_profile(
    current_user: User = Depends(get_current_active_user)
):
    """
    Get current user profile (Protected endpoint)
    
    Requires valid JWT token in Authorization header.
    """
    return current_user


# ======================= ALTERNATIVE LOGIN (JSON) =======================

@app.post(
    "/api/login/json",
    response_model=Token,
    tags=["Authentication"]
)
async def login_json(login_data: LoginRequest, db: Session = Depends(get_db)):
    """
    Login using JSON body (alternative to form-data)
    
    - **username**: Username or email
    - **password**: User password
    """
    user = authenticate_user(db, login_data.username, login_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username, "user_id": user.id},
        expires_delta=access_token_expires
    )
    
    return Token(access_token=access_token, token_type="bearer")


# ======================= RUN APPLICATION =======================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

