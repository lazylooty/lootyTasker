from pydantic import BaseModel
from datetime import datetime
from typing import Optional

from src.enums.enum import Status, RepeatType, Action


class BaseTask(BaseModel):
    title: str
    description: Optional[str]
    category: Optional[str]
    status: Status


#+------+#
#+-Task-+#
#+------+#
class Task(BaseTask):
    priority: int
    planned_time: Optional[datetime]


class SendTask(Task):
    id: int
    created_at: datetime
    updated_at: datetime


class GetTask(Task):
    pass


class UpdateTask(BaseModel):
    title: Optional[str]
    description: Optional[str]
    category: Optional[str]
    status: Optional[Status]
    

#+---------------+#
#+-RecuttingTask-+#
#+---------------+#
class RecuttingTask(BaseTask):
    repeat_type: RepeatType
    interval_value: int
    weekdays: str
    end_date: Optional[datetime]


class SendRecuttingTask(RecuttingTask):
    id: int
    created_at: datetime
    updated_at: datetime


class GetRecuttingTask(RecuttingTask):
    pass


class UpdateReccuttingTask(UpdateTask):
    repeat_type: Optional[RepeatType]
    interval_value: Optional[int]
    weekdays: Optional[str]
    end_date: Optional[datetime]


#+-------------+#
#+-TaskHistory-+#
#+-------------+#
class TaskHistory(BaseModel):
    id: int
    task_id: int
    action: Action
    from_status: Status
    to_status: Status
    timestamp: datetime