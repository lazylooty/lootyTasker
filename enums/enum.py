from enum import Enum


class WeekStart(str, Enum):
    monday="monday"
    sunday="sunday"


class Status(str, Enum):
    pending="pending"
    done="done"
    skipped="skipped"
    moved="moved"
    

class RepeatType(str, Enum):
    daily="daily"
    weekly="weekly"
    monthly="monthly"
    yearly="yearly"
    every_x_days="every_x_days"


class Action(str, Enum):
    created="created"
    updated="updated"
    completed="completed"
    deleted="deleted"