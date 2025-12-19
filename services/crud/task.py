# services/crud/task.py


from fastapi import HTTPException, status

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.schemas.task import GetTask, SendTask
from src.models.task import TaskORM

#==========================#
#===========Task===========#
#===========CRUD===========#
#==========================#

#===Create===#
def create_task_func(db: Session, task: GetTask) -> SendTask:
    task_orm = TaskORM(**task.model_dump(exclude_unset=True))
    db.add(task_orm)
    db.commit()
    db.refresh(task_orm)
    return SendTask.model_validate(task_orm, from_attributes=True)

#===Read===#
def read_task_func(db: Session, task_id: int) -> SendTask:
    task_orm = db.get(TaskORM, task_id) 
    if not task_orm: 
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            "Task not found"
        )
    return SendTask.model_validate(task_orm, from_attributes=True)

def read_tasks_func(db: Session) -> list[SendTask]:
    result_orm = db.execute(select(TaskORM)).scalars().all()
    return [
    SendTask.model_validate(
        task, 
        from_attributes=True
    ) 
    for task in result_orm
    ]

#===Update===#
def update_task_func(
    db: Session, 
    task_id: int,
    data: GetTask
) -> SendTask:
    current_task = db.get(TaskORM, task_id)
    if not current_task:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            "Task not found"
        )

    for key, value in data.model_dump(exclude_unset=True).items():
        if hasattr(current_task, key):
            setattr(current_task, key, value)

    db.commit()
    db.refresh(current_task)
    return SendTask.model_validate(current_task, from_attributes=True)

#===Delete===#
def delete_task_func(db: Session, task_id: int) -> dict[str, str]:
    task = db.get(TaskORM, task_id)
    if not task:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            "Task not found"
        )
    db.delete(task)
    db.commit()
    return {"msg": "User has been succrssfully deleted!"}