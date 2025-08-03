from sqlalchemy.orm import Session
from app.models.campaignrecipient import CampaignRecipient
from app.schemas.campaignrecipient import CampaignRecipientCreate, CampaignRecipientUpdate

def create_campaignrecipient(db: Session, data: CampaignRecipientCreate):
    item = CampaignRecipient(**data.dict())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_campaignrecipients(db: Session, skip: int = 0, limit: int = 100):
    return db.query(CampaignRecipient).offset(skip).limit(limit).all()

def get_campaignrecipient(db: Session, item_id: int):
    return db.query(CampaignRecipient).filter(CampaignRecipient.id == item_id).first()

def update_campaignrecipient(db: Session, item_id: int, data: CampaignRecipientUpdate):
    item = get_campaignrecipient(db, item_id)
    if not item:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item

def delete_campaignrecipient(db: Session, item_id: int):
    item = get_campaignrecipient(db, item_id)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False