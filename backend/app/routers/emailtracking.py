from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.emailtracking import EmailTrackingCreate, EmailTrackingUpdate, EmailTrackingOut
from app.services import emailtracking as emailtracking_service
from app.database import SessionLocal

router = APIRouter(prefix="/emailtrackings", tags=["EmailTrackings"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=EmailTrackingOut)
def create_emailtracking(item: EmailTrackingCreate, db: Session = Depends(get_db)):
    return emailtracking_service.create_emailtracking_service(db, item)

@router.get("/", response_model=list[EmailTrackingOut])
def list_emailtrackings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return emailtracking_service.get_emailtrackings_service(db, skip, limit)

@router.get("/{{item_id}}", response_model=EmailTrackingOut)
def get_emailtracking(item_id: int, db: Session = Depends(get_db)):
    item = emailtracking_service.get_emailtracking_service(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="EmailTracking not found")
    return item

@router.put("/{{item_id}}", response_model=EmailTrackingOut)
def update_emailtracking(item_id: int, data: EmailTrackingUpdate, db: Session = Depends(get_db)):
    return emailtracking_service.update_emailtracking_service(db, item_id, data)

@router.delete("/{{item_id}}")
def delete_emailtracking(item_id: int, db: Session = Depends(get_db)):
    if not emailtracking_service.delete_emailtracking_service(db, item_id):
        raise HTTPException(status_code=404, detail="EmailTracking not found")
    return {{"detail": "EmailTracking deleted"}}