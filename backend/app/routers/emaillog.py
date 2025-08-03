from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.emaillog import EmailLogCreate, EmailLogUpdate, EmailLogOut
from app.services import emaillog as emaillog_service
from app.database import SessionLocal

router = APIRouter(prefix="/emaillogs", tags=["EmailLogs"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=EmailLogOut)
def create_emaillog(item: EmailLogCreate, db: Session = Depends(get_db)):
    return emaillog_service.create_emaillog_service(db, item)

@router.get("/", response_model=list[EmailLogOut])
def list_emaillogs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return emaillog_service.get_emaillogs_service(db, skip, limit)

@router.get("/{{item_id}}", response_model=EmailLogOut)
def get_emaillog(item_id: int, db: Session = Depends(get_db)):
    item = emaillog_service.get_emaillog_service(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="EmailLog not found")
    return item

@router.put("/{{item_id}}", response_model=EmailLogOut)
def update_emaillog(item_id: int, data: EmailLogUpdate, db: Session = Depends(get_db)):
    return emaillog_service.update_emaillog_service(db, item_id, data)

@router.delete("/{{item_id}}")
def delete_emaillog(item_id: int, db: Session = Depends(get_db)):
    if not emaillog_service.delete_emaillog_service(db, item_id):
        raise HTTPException(status_code=404, detail="EmailLog not found")
    return {{"detail": "EmailLog deleted"}}