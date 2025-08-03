from sqlalchemy.orm import Session
from app.schemas.campaignrecipient import CampaignRecipientCreate, CampaignRecipientUpdate
from app.crud import campaignrecipient as crud_campaignrecipient

def create_campaignrecipient_service(db: Session, data: CampaignRecipientCreate):
    return crud_campaignrecipient.create_campaignrecipient(db, data)

def get_campaignrecipients_service(db: Session, skip: int = 0, limit: int = 100):
    return crud_campaignrecipient.get_campaignrecipients(db, skip, limit)

def get_campaignrecipient_service(db: Session, item_id: int):
    return crud_campaignrecipient.get_campaignrecipient(db, item_id)

def update_campaignrecipient_service(db: Session, item_id: int, data: CampaignRecipientUpdate):
    return crud_campaignrecipient.update_campaignrecipient(db, item_id, data)

def delete_campaignrecipient_service(db: Session, item_id: int):
    return crud_campaignrecipient.delete_campaignrecipient(db, item_id)