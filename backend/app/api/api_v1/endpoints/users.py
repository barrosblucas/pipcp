from typing import Any, List
from fastapi import APIRouter, Body, Depends, HTTPException
from app.models.user import User
from app.schemas.user import User as UserSchema, UserCreate
from app.api import deps
from app.core.security import get_password_hash

router = APIRouter()

@router.get("/", response_model=List[UserSchema])
async def read_users(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    users = await User.find_all().skip(skip).limit(limit).to_list()
    return users

@router.post("/", response_model=UserSchema)
async def create_user(
    *,
    user_in: UserCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    user = await User.find_one(User.email == user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exists in the system.",
        )
    user = User(
        email=user_in.email,
        hashed_password=get_password_hash(user_in.password),
        full_name=user_in.full_name,
        role=user_in.role,
        is_active=user_in.is_active,
    )
    await user.create()
    return user
