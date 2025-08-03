from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserUpdate
from app.crud import user as crud_user

def create_user_service(db: Session, data: UserCreate):
    return crud_user.create_user(db, data)

def get_users_service(db: Session, skip: int = 0, limit: int = 100):
    return crud_user.get_users(db, skip, limit)

def get_user_service(db: Session, item_id: int):
    return crud_user.get_user(db, item_id)

def update_user_service(db: Session, item_id: int, data: UserUpdate):
    return crud_user.update_user(db, item_id, data)

def delete_user_service(db: Session, item_id: int):
    return crud_user.delete_user(db, item_id)