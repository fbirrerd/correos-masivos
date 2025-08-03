from sqlalchemy.orm import Session
from app.schemas.campaignversion import CampaignVersionCreate, CampaignVersionUpdate
from app.crud import campaignversion as crud_campaignversion

def create_campaignversion_service(db: Session, data: CampaignVersionCreate):
    return crud_campaignversion.create_campaignversion(db, data)

def get_campaignversions_service(db: Session, skip: int = 0, limit: int = 100):
    return crud_campaignversion.get_campaignversions(db, skip, limit)

def get_campaignversion_service(db: Session, item_id: int):
    return crud_campaignversion.get_campaignversion(db, item_id)

def update_campaignversion_service(db: Session, item_id: int, data: CampaignVersionUpdate):
    return crud_campaignversion.update_campaignversion(db, item_id, data)

def delete_campaignversion_service(db: Session, item_id: int):
    return crud_campaignversion.delete_campaignversion(db, item_id)