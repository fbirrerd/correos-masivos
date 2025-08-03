from sqlalchemy.orm import Session
from app.schemas.emailtracking import EmailTrackingCreate, EmailTrackingUpdate
from app.crud import emailtracking as crud_emailtracking

def create_emailtracking_service(db: Session, data: EmailTrackingCreate):
    return crud_emailtracking.create_emailtracking(db, data)

def get_emailtrackings_service(db: Session, skip: int = 0, limit: int = 100):
    return crud_emailtracking.get_emailtrackings(db, skip, limit)

def get_emailtracking_service(db: Session, item_id: int):
    return crud_emailtracking.get_emailtracking(db, item_id)

def update_emailtracking_service(db: Session, item_id: int, data: EmailTrackingUpdate):
    return crud_emailtracking.update_emailtracking(db, item_id, data)

def delete_emailtracking_service(db: Session, item_id: int):
    return crud_emailtracking.delete_emailtracking(db, item_id)