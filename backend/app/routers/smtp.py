from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.smtp import SmtpCreate, SmtpUpdate, SmtpOut
from app.services import smtp as smtp_service
from app.database import SessionLocal

router = APIRouter(prefix="/smtps", tags=["Smtps"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=SmtpOut)
def create_smtp(item: SmtpCreate, db: Session = Depends(get_db)):
    return smtp_service.create_smtp_service(db, item)

@router.get("/", response_model=list[SmtpOut])
def list_smtps(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return smtp_service.get_smtps_service(db, skip, limit)

@router.get("/{{item_id}}", response_model=SmtpOut)
def get_smtp(item_id: int, db: Session = Depends(get_db)):
    item = smtp_service.get_smtp_service(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Smtp not found")
    return item

@router.put("/{{item_id}}", response_model=SmtpOut)
def update_smtp(item_id: int, data: SmtpUpdate, db: Session = Depends(get_db)):
    return smtp_service.update_smtp_service(db, item_id, data)

@router.delete("/{{item_id}}")
def delete_smtp(item_id: int, db: Session = Depends(get_db)):
    if not smtp_service.delete_smtp_service(db, item_id):
        raise HTTPException(status_code=404, detail="Smtp not found")
    return {{"detail": "Smtp deleted"}}