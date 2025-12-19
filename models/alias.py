from typing import Annotated
from datetime import datetime, UTC

from sqlalchemy import text, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column

from src.enums.enum import (
    Status,
    Action,
    RepeatType,
    WeekStart
)

intpk = Annotated[int, mapped_column(primary_key=True)]
created_at = Annotated[datetime, mapped_column(
    server_default=text("TIMEZONE('utc', now())")
)]
updated_at = Annotated[datetime, mapped_column(
    server_default=text("TIMEZONE('utc', now())"),
    server_onupdate=text("TIMEZONE('utc', now())")
)]
status = Annotated[
    Status,
    mapped_column(
        SQLEnum(
            Status, 
            name="status_enum",
            native_enum=True
        )
    )
]
action = Annotated[
    Action,
    mapped_column(
        SQLEnum(
            Action,
            name="action_enum",
            native_enum=True
        ),
    )
]
repeat_type = Annotated[
    RepeatType,
    mapped_column(
        SQLEnum(
            RepeatType,
            name="repeat_type_enum",
            native_enum=True
        )
    )
]
week_start = Annotated[
    WeekStart,
    mapped_column(
        SQLEnum(
            WeekStart,
            name="week_start_enum",
            native_enum=True
        )
    )
]
