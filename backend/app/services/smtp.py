from sqlalchemy.orm import Session
from app.schemas.smtp import SmtpCreate, SmtpUpdate
from app.crud import smtp as crud_smtp

def create_smtp_service(db: Session, data: SmtpCreate):
    return crud_smtp.create_smtp(db, data)

def get_smtps_service(db: Session, skip: int = 0, limit: int = 100):
    return crud_smtp.get_smtps(db, skip, limit)

def get_smtp_service(db: Session, item_id: int):
    return crud_smtp.get_smtp(db, item_id)

def update_smtp_service(db: Session, item_id: int, data: SmtpUpdate):
    return crud_smtp.update_smtp(db, item_id, data)

def delete_smtp_service(db: Session, item_id: int):
    return crud_smtp.delete_smtp(db, item_id)