from sqlalchemy.orm import Session
from app.schemas.campaign import CampaignCreate, CampaignUpdate
from app.crud import campaign as crud_campaign

def create_campaign_service(db: Session, data: CampaignCreate):
    return crud_campaign.create_campaign(db, data)

def get_campaigns_service(db: Session, skip: int = 0, limit: int = 100):
    return crud_campaign.get_campaigns(db, skip, limit)

def get_campaign_service(db: Session, item_id: int):
    return crud_campaign.get_campaign(db, item_id)

def update_campaign_service(db: Session, item_id: int, data: CampaignUpdate):
    return crud_campaign.update_campaign(db, item_id, data)

def delete_campaign_service(db: Session, item_id: int):
    return crud_campaign.delete_campaign(db, item_id)