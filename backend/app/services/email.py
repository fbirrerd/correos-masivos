from sqlalchemy.orm import Session
from app.schemas.email import EmailCreate, EmailUpdate
from app.crud import email as crud_email

def create_email_service(db: Session, data: EmailCreate):
    return crud_email.create_email(db, data)

def get_emails_service(db: Session, skip: int = 0, limit: int = 100):
    return crud_email.get_emails(db, skip, limit)

def get_email_service(db: Session, item_id: int):
    return crud_email.get_email(db, item_id)

def update_email_service(db: Session, item_id: int, data: EmailUpdate):
    return crud_email.update_email(db, item_id, data)

def delete_email_service(db: Session, item_id: int):
    return crud_email.delete_email(db, item_id)