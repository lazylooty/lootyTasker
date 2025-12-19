# src.services.crud.user.py


from fastapi import HTTPException, status

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.schemas.user import SendUser, UpdateUser
from src.models.user import UserORM
from src.core.security import hash_password, verify_password

#==========================#
#===========User===========#
#===========CRUD===========#
#==========================#

#===Create===#
def create_user_func(
    db: Session, 
    email: str, 
    password: str
) -> SendUser:
    user = UserORM(
        email=email,
        password=hash_password(password),
        is_active=True
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return SendUser.model_validate(user, from_attributes=True)

#===Read===#
#===Read user by id===#
def read_user_func(db: Session, user_id: int) -> SendUser:
    user_orm = db.get(UserORM, user_id)
    if not user_orm:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            "User not found :("
        )

    return SendUser.model_validate(user_orm, from_attributes=True)
    
#===Read all users===#
def read_users_func(db: Session) -> list[SendUser]:
    # ----->scalars()<-----.all() здесь нужен, что бы возвращились 
    # не картежи с 1 моделью UserORM, а сами модели.
    # без .scalars() -> (<UserORM1>,), (<UserORM2>,)
    result_orm = db.execute(select(UserORM)).scalars().all()
    return [
        SendUser.model_validate(
            row,
            from_attributes=True
        )
        for row in result_orm
    ]

#===Update===#
#===Update user information===#
def update_user_func(
    db: Session,
    user_id: int, 
    data: UpdateUser
) -> SendUser:
    current_user = db.get(UserORM, user_id)
    if not current_user:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            "User not found :("
        )

    for key, value in data.model_dump(exclude_unset=True).items():
        if hasattr(current_user, key):
            setattr(current_user, key, value)

    db.commit()
    db.refresh(current_user)
    return SendUser.model_validate(current_user, from_attributes=True)
    
#===Update user password===#
def change_user_password_func(
    db: Session,
    user_id: int,
    password: str,
    new_password: str
) -> dict[str, str]:
    user = db.get(UserORM, user_id)
    if not user:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, 
            "User not found :("
        )
    
    if not (verify_password(password, user.password)):
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED,
            "Password is not correct >:("
        )

    user.password = hash_password(new_password)
    db.commit()
    db.refresh(user)
    return {"msg": "Password has been successfully updated!"}


#===Delete===#
def delete_user_func(db: Session, user_id: int) -> dict[str, str]:
    user = db.get(UserORM, user_id)
    if not user:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            "User not found :("
        )

    db.delete(user)
    db.commit()
    return {"msg": "User has been succrssfully deleted!"}
