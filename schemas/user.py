from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional

from src.enums.enum import WeekStart


class User(BaseModel):
    email: str
    timezone: Optional[int]
    week_start: Optional[WeekStart]
    date_format: Optional[str]


class SendUser(User):
    id: int
    created_at: datetime
    is_active: bool


class CreateUser(BaseModel):
    email: str
    password: str

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v.encode()) > 10_000:
            raise ValueError("Password too large")
        return v

class UpdateUser(BaseModel):
    email: Optional[str]
    timezone: Optional[int]
    week_start: Optional[WeekStart]
    date_format: Optional[str]


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"