from sqlalchemy import ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import (
    mapped_column, 
    Mapped,
    relationship
)

from datetime import datetime
from typing import Optional

from src.db.base import Base, str_128, str_256
from src.models.alias import (
    intpk,
    created_at,
    updated_at,
    status,
    action,
    repeat_type,
)


class TaskORM(Base):
    __tablename__ = "tasks"

    id: Mapped[intpk]
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    day_id: Mapped[int] = mapped_column(ForeignKey("days.id"))
    title: Mapped[str_128]
    description: Mapped[Optional[str_256]]
    category: Mapped[Optional[str]] # лучше вынести в отдельную таблицу
    status: Mapped[status]
    priority: Mapped[int]
    planned_time: Mapped[Optional[datetime]]
    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]
    source_recurring_id: Mapped[Optional[int]] = (
        mapped_column(ForeignKey("recurring_tasks.id"))
    )

    user = relationship("UserORM", back_populates="tasks")
    day = relationship("DayORM", back_populates="tasks")
    recurring_task = relationship("RecurringTaskORM")


class RecurringTaskORM(Base):
    __tablename__ = "recurring_tasks"

    id: Mapped[intpk]
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    title: Mapped[str_128]
    description: Mapped[Optional[str_256]]
    category: Mapped[Optional[str]]
    repeat_type: Mapped[repeat_type]
    interval_value: Mapped[int]
    weekdays: Mapped[str] #"0010010" лучше поменять
    end_date: Mapped[Optional[datetime]]
    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]

    tasks = relationship("TaskORM")


class TaskHistoryORM(Base):
    __tablename__ = "history_tasks"

    id: Mapped[intpk]
    task_id: Mapped[int] = mapped_column(ForeignKey("tasks.id"))
    action: Mapped[action]
    from_status: Mapped[status]
    to_status: Mapped[status]
    timestamp: Mapped[datetime]