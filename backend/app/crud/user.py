from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate

def create_user(db: Session, data: UserCreate):
    item = User(**data.dict())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(User).offset(skip).limit(limit).all()

def get_user(db: Session, item_id: int):
    return db.query(User).filter(User.id == item_id).first()

def update_user(db: Session, item_id: int, data: UserUpdate):
    item = get_user(db, item_id)
    if not item:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item

def delete_user(db: Session, item_id: int):
    item = get_user(db, item_id)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False