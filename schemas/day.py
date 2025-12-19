from pydantic import BaseModel
from datetime import datetime
from typing import Optional

from src.enums.enum import WeekStart


class Day(BaseModel):
    date: datetime
    note: Optional[str]
    created_at: datetime
    updated_at: datetime

class SendDay(Day):
    id: int

class GetDay(Day):
    pass