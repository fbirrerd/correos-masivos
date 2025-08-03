from sqlalchemy.orm import Session
from app.models.client import Client
from app.schemas.client import ClientCreate, ClientUpdate

def create_client(db: Session, data: ClientCreate):
    item = Client(**data.dict())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_clients(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Client).offset(skip).limit(limit).all()

def get_client(db: Session, item_id: int):
    return db.query(Client).filter(Client.id == item_id).first()

def update_client(db: Session, item_id: int, data: ClientUpdate):
    item = get_client(db, item_id)
    if not item:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item

def delete_client(db: Session, item_id: int):
    item = get_client(db, item_id)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False