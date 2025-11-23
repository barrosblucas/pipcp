from datetime import timedelta
from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app.core import security
from app.core.config import settings
from app.models.user import User
from app.schemas.token import Token
from app.schemas.user import User as UserSchema
from app.api import deps

router = APIRouter()

@router.post("/login", response_model=Token)
async def login_access_token(form_data: OAuth2PasswordRequestForm = Depends()) -> Any:
    user = await User.find_one(User.email == form_data.username)
    print(f"Login attempt for: {form_data.username}")
    if not user:
        print("User not found")
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    
    print(f"User found: {user.email}")
    is_valid = security.verify_password(form_data.password, user.hashed_password)
    print(f"Password valid: {is_valid}")
    
    if not is_valid:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    elif not user.is_active:
        print("User inactive")
        raise HTTPException(status_code=400, detail="Inactive user")
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": security.create_access_token(
            user.id, expires_delta=access_token_expires
        ),
        "token_type": "bearer",
    }

@router.get("/me", response_model=UserSchema)
async def read_users_me(
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    return current_user
