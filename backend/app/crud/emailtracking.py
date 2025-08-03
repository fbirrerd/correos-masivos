from sqlalchemy.orm import Session
from app.models.emailtracking import EmailTracking
from app.schemas.emailtracking import EmailTrackingCreate, EmailTrackingUpdate

def create_emailtracking(db: Session, data: EmailTrackingCreate):
    item = EmailTracking(**data.dict())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_emailtrackings(db: Session, skip: int = 0, limit: int = 100):
    return db.query(EmailTracking).offset(skip).limit(limit).all()

def get_emailtracking(db: Session, item_id: int):
    return db.query(EmailTracking).filter(EmailTracking.id == item_id).first()

def update_emailtracking(db: Session, item_id: int, data: EmailTrackingUpdate):
    item = get_emailtracking(db, item_id)
    if not item:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item

def delete_emailtracking(db: Session, item_id: int):
    item = get_emailtracking(db, item_id)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False