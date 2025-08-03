from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.adminuser import AdminUserCreate, AdminUserUpdate, AdminUserOut
from app.services import adminuser as adminuser_service
from app.database import SessionLocal

router = APIRouter(prefix="/adminusers", tags=["AdminUsers"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=AdminUserOut)
def create_adminuser(item: AdminUserCreate, db: Session = Depends(get_db)):
    return adminuser_service.create_adminuser_service(db, item)

@router.get("/", response_model=list[AdminUserOut])
def list_adminusers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return adminuser_service.get_adminusers_service(db, skip, limit)

@router.get("/{{item_id}}", response_model=AdminUserOut)
def get_adminuser(item_id: int, db: Session = Depends(get_db)):
    item = adminuser_service.get_adminuser_service(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="AdminUser not found")
    return item

@router.put("/{{item_id}}", response_model=AdminUserOut)
def update_adminuser(item_id: int, data: AdminUserUpdate, db: Session = Depends(get_db)):
    return adminuser_service.update_adminuser_service(db, item_id, data)

@router.delete("/{{item_id}}")
def delete_adminuser(item_id: int, db: Session = Depends(get_db)):
    if not adminuser_service.delete_adminuser_service(db, item_id):
        raise HTTPException(status_code=404, detail="AdminUser not found")
    return {{"detail": "AdminUser deleted"}}