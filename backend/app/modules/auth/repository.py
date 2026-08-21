from typing import Sequence
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, user_id: int) -> User | None:
        return self.session.get(User, user_id)

    def get_by_email(self, email: str) -> User | None:
        return self.session.scalar(select(User).where(User.email == email.strip().lower()))

    def create(self, email: str, password_hash_str: str, role: str = "USER") -> User:
        user = User(email=email.strip().lower(), password_hash=password_hash_str, role=role)
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    def list_respondents(self) -> Sequence[User]:
        return self.session.scalars(select(User).where(User.role == "USER").order_by(User.email)).all()
