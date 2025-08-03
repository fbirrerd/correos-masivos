from sqlalchemy.orm import Session
from app.schemas.adminuser import AdminUserCreate, AdminUserUpdate
from app.crud import adminuser as crud_adminuser

def create_adminuser_service(db: Session, data: AdminUserCreate):
    return crud_adminuser.create_adminuser(db, data)

def get_adminusers_service(db: Session, skip: int = 0, limit: int = 100):
    return crud_adminuser.get_adminusers(db, skip, limit)

def get_adminuser_service(db: Session, item_id: int):
    return crud_adminuser.get_adminuser(db, item_id)

def update_adminuser_service(db: Session, item_id: int, data: AdminUserUpdate):
    return crud_adminuser.update_adminuser(db, item_id, data)

def delete_adminuser_service(db: Session, item_id: int):
    return crud_adminuser.delete_adminuser(db, item_id)