# api/v1/endpoints/user.py


from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.dependensies import get_sync_session
from src.schemas.user import (
    CreateUser,
    SendUser, 
    UpdateUser, 
    Token
)
from src.services.auth import authenticate_user, create_token
from src.services.crud.user import (
    create_user_func,
    read_user_func,
    read_users_func,
    update_user_func,
    change_user_password_func,
    delete_user_func
)


router = APIRouter(prefix="/users", tags=["users"])

#===Register new user===#
@router.post("/register", response_model=SendUser)
async def register(
    data: CreateUser,
    db: Session = Depends(get_sync_session),
):
    new_user = create_user_func(db, data.email, data.password)
    return new_user

#===Login user===#
@router.post("/login", response_model=Token)
async def login(
    data: CreateUser,
    db: Session = Depends(get_sync_session),
):
    user = authenticate_user(db, data.email, data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )

    token = create_token(user)
    return {"access_token": token}

#===Get User by id===#
@router.get("/get/{id}", response_model=SendUser)
async def get_user(id: int, db: Session = Depends(get_sync_session)):
    return read_user_func(db, id)

#===Get users===#
@router.get("/get", response_model=list[SendUser])
async def get_users(db: Session = Depends(get_sync_session)):
    return read_users_func(db)

#===Patch user===#
@router.patch("/patch/{id}", response_model=SendUser)
async def patch_user(
    id: int, 
    user_data: UpdateUser,
    db: Session = Depends(get_sync_session)
):
    return update_user_func(
        db=db,
        user_id=id,
        data=user_data
    )

#===Change user password===#
@router.patch("/change-password/{id}", response_model=dict[str, str])
async def change_password(
    id: int, 
    password: str, 
    new_password: str, 
    db: Session = Depends(get_sync_session)
):
    return change_user_password_func(
        db=db,
        user_id=id,
        password=password,
        new_password=new_password
    )

#===Delete user by id===#
@router.delete("/delete/{id}", response_model=dict[str, str])
async def delete_user(id: int, db: Session = Depends(get_sync_session)):
    return delete_user_func(db, user_id=id)