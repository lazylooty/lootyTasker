# src.services.auth.py


from sqlalchemy.orm import Session
from datetime import timedelta

from src.models.user import UserORM
from src.core.security import (
    hash_password,
    verify_password,
    create_access_token
)
from src.core.config import settings


def authenticate_user(db: Session, email: str, password: str) -> UserORM | None:
    user = db.query(UserORM).filter(UserORM.email == email).first()
    if not user:
        return
    if not verify_password(password, user.password):
        return
    return user
    

def create_token(user: UserORM) -> str:
    return create_access_token(
        data={"sub": str(user.id)},
        expires_delta=timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    )