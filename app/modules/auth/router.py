from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.security import create_access_token
from app.database.connection import get_db
from app.modules.auth.dependencies import get_current_user
from app.modules.auth.schemas import (
    LoginRequest,
    LoginResponse,
    RegisterRequest,
)
from app.modules.auth.service import (
    login_user,
    register_user,
)
from app.modules.users.model import User
from app.modules.users.schemas import UserResponse


router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    data: RegisterRequest,
    db: Session = Depends(get_db),
) -> User:
    return register_user(
        db=db,
        data=data,
    )


@router.post(
    "/login",
    response_model=LoginResponse,
    status_code=status.HTTP_200_OK,
)
def login(
    data: LoginRequest,
    db: Session = Depends(get_db),
) -> LoginResponse:
    user = login_user(
        db=db,
        data=data,
    )

    access_token = create_access_token(
        subject=str(user.id),
    )

    return LoginResponse(
        access_token=access_token,
        token_type="bearer",
    )


@router.get(
    "/me",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK,
)
def me(
    current_user: User = Depends(get_current_user),
) -> User:
    return current_user
