from sqlalchemy.orm import Session
from app.schemas.emaillog import EmailLogCreate, EmailLogUpdate
from app.crud import emaillog as crud_emaillog

def create_emaillog_service(db: Session, data: EmailLogCreate):
    return crud_emaillog.create_emaillog(db, data)

def get_emaillogs_service(db: Session, skip: int = 0, limit: int = 100):
    return crud_emaillog.get_emaillogs(db, skip, limit)

def get_emaillog_service(db: Session, item_id: int):
    return crud_emaillog.get_emaillog(db, item_id)

def update_emaillog_service(db: Session, item_id: int, data: EmailLogUpdate):
    return crud_emaillog.update_emaillog(db, item_id, data)

def delete_emaillog_service(db: Session, item_id: int):
    return crud_emaillog.delete_emaillog(db, item_id)