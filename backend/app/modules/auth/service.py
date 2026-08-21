from typing import Sequence
from fastapi import HTTPException

from app.core.security import password_hash, create_access_token
from app.models.user import User
from app.modules.auth.repository import UserRepository
from app.modules.auth.schemas import RegisterRequest, LoginRequest, TokenOut, UserOut


class AuthService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def register(self, payload: RegisterRequest) -> dict:
        email = payload.email.strip().lower()
        if self.user_repo.get_by_email(email):
            raise HTTPException(409, "Email is already registered")
        user = self.user_repo.create(
            email=email,
            password_hash_str=password_hash.hash(payload.password),
            role="USER",
        )
        return {"access_token": create_access_token(user), "user": user}

    def login(self, payload: LoginRequest) -> dict:
        user = self.user_repo.get_by_email(payload.email)
        if not user or not user.is_active or not password_hash.verify(payload.password, user.password_hash):
            raise HTTPException(401, "Invalid email or password")
        return {"access_token": create_access_token(user), "user": user}

    def create_user_by_admin(self, payload: RegisterRequest) -> User:
        email = payload.email.strip().lower()
        if self.user_repo.get_by_email(email):
            raise HTTPException(409, "Email is already registered")
        return self.user_repo.create(
            email=email,
            password_hash_str=password_hash.hash(payload.password),
            role="USER",
        )

    def list_users(self) -> Sequence[User]:
        return self.user_repo.list_respondents()
