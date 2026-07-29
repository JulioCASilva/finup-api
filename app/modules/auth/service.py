from fastapi import HTTPException, status
from pwdlib import PasswordHash
from sqlalchemy.orm import Session

from app.modules.auth.schemas import LoginRequest, RegisterRequest
from app.modules.users.model import User
from app.modules.users.repository import UserRepository


password_hash = PasswordHash.recommended()


def register_user(
    db: Session,
    data: RegisterRequest,
) -> User:
    repository = UserRepository(db)

    normalized_email = data.email.lower()

    existing_user = repository.find_by_email(
        normalized_email,
    )

    if existing_user is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="E-mail já cadastrado",
        )

    hashed_password = password_hash.hash(
        data.password,
    )

    return repository.create(
        email=normalized_email,
        password_hash=hashed_password,
    )


def login_user(
    db: Session,
    data: LoginRequest,
) -> User:
    repository = UserRepository(db)

    normalized_email = data.email.lower()

    user = repository.find_by_email(
        normalized_email,
    )

    if user is None:
        raise_invalid_credentials_error()

    is_password_valid = password_hash.verify(
        data.password,
        user.password_hash,
    )

    if not is_password_valid:
        raise_invalid_credentials_error()

    return user


def raise_invalid_credentials_error() -> None:
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="E-mail ou senha inválidos",
        headers={
            "WWW-Authenticate": "Bearer",
        },
    )
