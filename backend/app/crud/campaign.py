from sqlalchemy.orm import Session
from app.models.campaign import Campaign
from app.schemas.campaign import CampaignCreate, CampaignUpdate

def create_campaign(db: Session, data: CampaignCreate):
    item = Campaign(**data.dict())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_campaigns(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Campaign).offset(skip).limit(limit).all()

def get_campaign(db: Session, item_id: int):
    return db.query(Campaign).filter(Campaign.id == item_id).first()

def update_campaign(db: Session, item_id: int, data: CampaignUpdate):
    item = get_campaign(db, item_id)
    if not item:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item

def delete_campaign(db: Session, item_id: int):
    item = get_campaign(db, item_id)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False