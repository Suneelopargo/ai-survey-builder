from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import current_user, admin_user
from app.models.user import User
from app.modules.auth.repository import UserRepository
from app.modules.auth.schemas import RegisterRequest, LoginRequest, UserOut, TokenOut
from app.modules.auth.service import AuthService

router = APIRouter(prefix="/api/auth", tags=["auth"])


def get_auth_service(session: Session = Depends(get_db)) -> AuthService:
    return AuthService(UserRepository(session))


@router.post("/register", response_model=TokenOut)
def register(payload: RegisterRequest, auth_service: AuthService = Depends(get_auth_service)):
    return auth_service.register(payload)


@router.post("/login", response_model=TokenOut)
def login(payload: LoginRequest, auth_service: AuthService = Depends(get_auth_service)):
    return auth_service.login(payload)


@router.get("/me", response_model=UserOut)
def me(user: User = Depends(current_user)):
    return user


@router.post("/users", response_model=UserOut)
def create_user(
    payload: RegisterRequest,
    auth_service: AuthService = Depends(get_auth_service),
    _: User = Depends(admin_user),
):
    return auth_service.create_user_by_admin(payload)


@router.get("/users", response_model=list[UserOut])
def list_users(
    auth_service: AuthService = Depends(get_auth_service),
    _: User = Depends(admin_user),
):
    return auth_service.list_users()
