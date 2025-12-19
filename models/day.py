from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import mapped_column, Mapped, relationship
from datetime import datetime
from typing import Optional

from src.db.base import Base
from src.models.alias import (
    intpk,
    created_at,
    updated_at
)


class DayORM(Base):
    __tablename__ = "days"

    id: Mapped[intpk]
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    date: Mapped[datetime]
    note: Mapped[Optional[str]] = mapped_column(String)
    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]
    
    user = relationship("UserORM", back_populates="days")
    tasks = relationship("TaskORM", back_populates="day")