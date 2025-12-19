from fastapi import APIRouter

from src.api.v1.endpoints.user import router as user_router
from src.api.v1.endpoints.task import router as task_router


api_router = APIRouter()
api_router.include_router(task_router)
api_router.include_router(user_router)