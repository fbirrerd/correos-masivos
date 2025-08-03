from sqlalchemy.orm import Session
from app.schemas.client import ClientCreate, ClientUpdate
from app.crud import client as crud_client

def create_client_service(db: Session, data: ClientCreate):
    return crud_client.create_client(db, data)

def get_clients_service(db: Session, skip: int = 0, limit: int = 100):
    return crud_client.get_clients(db, skip, limit)

def get_client_service(db: Session, item_id: int):
    return crud_client.get_client(db, item_id)

def update_client_service(db: Session, item_id: int, data: ClientUpdate):
    return crud_client.update_client(db, item_id, data)

def delete_client_service(db: Session, item_id: int):
    return crud_client.delete_client(db, item_id)