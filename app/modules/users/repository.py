from typing import Optional
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.users.model import User


class UserRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def find_by_email(self, email: str) -> Optional[User]:
        statement = select(User).where(
            User.email == email,
        )

        return self.db.scalar(statement)

    def find_by_id(self, user_id: UUID) -> Optional[User]:
        return self.db.get(
            User,
            user_id,
        )

    def create(
        self,
        *,
        email: str,
        password_hash: str,
    ) -> User:
        user = User(
            email=email,
            password_hash=password_hash,
        )

        self.db.add(user)

        try:
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise

        self.db.refresh(user)

        return user
