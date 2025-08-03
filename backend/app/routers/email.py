from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.email import EmailCreate, EmailUpdate, EmailOut
from app.services import email as email_service
from app.database import SessionLocal

router = APIRouter(prefix="/emails", tags=["Emails"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=EmailOut)
def create_email(item: EmailCreate, db: Session = Depends(get_db)):
    return email_service.create_email_service(db, item)

@router.get("/", response_model=list[EmailOut])
def list_emails(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return email_service.get_emails_service(db, skip, limit)

@router.get("/{{item_id}}", response_model=EmailOut)
def get_email(item_id: int, db: Session = Depends(get_db)):
    item = email_service.get_email_service(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Email not found")
    return item

@router.put("/{{item_id}}", response_model=EmailOut)
def update_email(item_id: int, data: EmailUpdate, db: Session = Depends(get_db)):
    return email_service.update_email_service(db, item_id, data)

@router.delete("/{{item_id}}")
def delete_email(item_id: int, db: Session = Depends(get_db)):
    if not email_service.delete_email_service(db, item_id):
        raise HTTPException(status_code=404, detail="Email not found")
    return {{"detail": "Email deleted"}}