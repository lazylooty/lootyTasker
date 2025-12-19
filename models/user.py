from sqlalchemy import Text
from sqlalchemy.orm import mapped_column, Mapped, relationship
from typing import Optional

from src.db.base import Base, str_256
from src.models.alias import (
    intpk,
    created_at,
    week_start
)


class UserORM(Base):
    __tablename__ = "users"

    id: Mapped[intpk]
    email: Mapped[str_256]
    password: Mapped[str] = mapped_column(Text)
    timezone: Mapped[Optional[int]]               #??????????? maybe timedelta for datetime.timezone?
    week_start: Mapped[Optional[week_start]]
    date_format: Mapped[Optional[str]] = mapped_column(default="%Y-%m-%dT%H:%M:%S")
    is_active: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[created_at]

    tasks = relationship("TaskORM", back_populates="user")
    days = relationship("DayORM", back_populates="user")