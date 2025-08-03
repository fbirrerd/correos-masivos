from sqlalchemy.orm import Session
from app.models.emaillog import EmailLog
from app.schemas.emaillog import EmailLogCreate, EmailLogUpdate

def create_emaillog(db: Session, data: EmailLogCreate):
    item = EmailLog(**data.dict())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_emaillogs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(EmailLog).offset(skip).limit(limit).all()

def get_emaillog(db: Session, item_id: int):
    return db.query(EmailLog).filter(EmailLog.id == item_id).first()

def update_emaillog(db: Session, item_id: int, data: EmailLogUpdate):
    item = get_emaillog(db, item_id)
    if not item:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item

def delete_emaillog(db: Session, item_id: int):
    item = get_emaillog(db, item_id)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False