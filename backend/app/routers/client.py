from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.client import ClientCreate, ClientUpdate, ClientOut
from app.services import client as client_service
from app.database import SessionLocal

router = APIRouter(prefix="/clients", tags=["Clients"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ClientOut)
def create_client(item: ClientCreate, db: Session = Depends(get_db)):
    return client_service.create_client_service(db, item)

@router.get("/", response_model=list[ClientOut])
def list_clients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return client_service.get_clients_service(db, skip, limit)

@router.get("/{{item_id}}", response_model=ClientOut)
def get_client(item_id: int, db: Session = Depends(get_db)):
    item = client_service.get_client_service(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Client not found")
    return item

@router.put("/{{item_id}}", response_model=ClientOut)
def update_client(item_id: int, data: ClientUpdate, db: Session = Depends(get_db)):
    return client_service.update_client_service(db, item_id, data)

@router.delete("/{{item_id}}")
def delete_client(item_id: int, db: Session = Depends(get_db)):
    if not client_service.delete_client_service(db, item_id):
        raise HTTPException(status_code=404, detail="Client not found")
    return {{"detail": "Client deleted"}}