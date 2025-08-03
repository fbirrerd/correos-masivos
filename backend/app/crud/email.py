from sqlalchemy.orm import Session
from app.models.email import Email
from app.schemas.email import EmailCreate, EmailUpdate

def create_email(db: Session, data: EmailCreate):
    item = Email(**data.dict())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_emails(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Email).offset(skip).limit(limit).all()

def get_email(db: Session, item_id: int):
    return db.query(Email).filter(Email.id == item_id).first()

def update_email(db: Session, item_id: int, data: EmailUpdate):
    item = get_email(db, item_id)
    if not item:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item

def delete_email(db: Session, item_id: int):
    item = get_email(db, item_id)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False