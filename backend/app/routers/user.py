from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserUpdate, UserOut
from app.services import user as user_service
from app.database import SessionLocal

router = APIRouter(prefix="/users", tags=["Users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=UserOut)
def create_user(item: UserCreate, db: Session = Depends(get_db)):
    return user_service.create_user_service(db, item)

@router.get("/", response_model=list[UserOut])
def list_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return user_service.get_users_service(db, skip, limit)

@router.get("/{{item_id}}", response_model=UserOut)
def get_user(item_id: int, db: Session = Depends(get_db)):
    item = user_service.get_user_service(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="User not found")
    return item

@router.put("/{{item_id}}", response_model=UserOut)
def update_user(item_id: int, data: UserUpdate, db: Session = Depends(get_db)):
    return user_service.update_user_service(db, item_id, data)

@router.delete("/{{item_id}}")
def delete_user(item_id: int, db: Session = Depends(get_db)):
    if not user_service.delete_user_service(db, item_id):
        raise HTTPException(status_code=404, detail="User not found")
    return {{"detail": "User deleted"}}