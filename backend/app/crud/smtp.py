from sqlalchemy.orm import Session
from app.models.smtp import Smtp
from app.schemas.smtp import SmtpCreate, SmtpUpdate

def create_smtp(db: Session, data: SmtpCreate):
    item = Smtp(**data.dict())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_smtps(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Smtp).offset(skip).limit(limit).all()

def get_smtp(db: Session, item_id: int):
    return db.query(Smtp).filter(Smtp.id == item_id).first()

def update_smtp(db: Session, item_id: int, data: SmtpUpdate):
    item = get_smtp(db, item_id)
    if not item:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item

def delete_smtp(db: Session, item_id: int):
    item = get_smtp(db, item_id)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False