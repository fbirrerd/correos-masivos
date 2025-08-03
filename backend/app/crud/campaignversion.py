from sqlalchemy.orm import Session
from app.models.campaignversion import CampaignVersion
from app.schemas.campaignversion import CampaignVersionCreate, CampaignVersionUpdate

def create_campaignversion(db: Session, data: CampaignVersionCreate):
    item = CampaignVersion(**data.dict())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_campaignversions(db: Session, skip: int = 0, limit: int = 100):
    return db.query(CampaignVersion).offset(skip).limit(limit).all()

def get_campaignversion(db: Session, item_id: int):
    return db.query(CampaignVersion).filter(CampaignVersion.id == item_id).first()

def update_campaignversion(db: Session, item_id: int, data: CampaignVersionUpdate):
    item = get_campaignversion(db, item_id)
    if not item:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item

def delete_campaignversion(db: Session, item_id: int):
    item = get_campaignversion(db, item_id)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False