# api/v1/endpoints/task.py


from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.dependensies import get_sync_session
from src.schemas.task import (
    SendTask,
    GetTask,
    UpdateTask,
    SendRecuttingTask,
    GetRecuttingTask,
    UpdateReccuttingTask
)
from src.services.crud.task import (
    create_task_func,
    read_task_func,
    read_tasks_func,
    update_task_func,
    delete_task_func
)

router = APIRouter(prefix="/task", tags=["task"])


#===Create new task===#
@router.post("/create", response_model=SendTask)
async def create_task(new_task: GetTask, db: Session = Depends(get_sync_session)):
    return create_task_func(db=db, task=new_task)

#===Get task by id===#
@router.get("/get/{id}", response_model=SendTask)
async def get_task(id: int, db: Session = Depends(get_sync_session)):
    return read_task_func(db=db, task_id=id)

#===Get tasks===#
@router.get("/get", response_model=list[SendTask])
async def get_tasks(db: Session = Depends(get_sync_session)):
    return read_tasks_func(db=db)

#===Update task===#
@router.patch("/patch", response_model=SendTask)
async def patch_task(
    id: int,
    data: UpdateTask,
    db: Session = Depends(get_sync_session)
):
    return update_task_func(
        db=db,
        task_id=id,
        data=data
    )

#===Delete task===#
@router.delete("/delete", response_model=dict[str, str])
async def delete_task(
    id: int,
    db: Session = Depends(get_sync_session)
):
    return delete_task_func(db=db, task_id=id)