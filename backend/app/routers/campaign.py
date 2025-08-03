from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.campaign import CampaignCreate, CampaignUpdate, CampaignOut
from app.services import campaign as campaign_service
from app.database import SessionLocal

router = APIRouter(prefix="/campaigns", tags=["Campaigns"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CampaignOut)
def create_campaign(item: CampaignCreate, db: Session = Depends(get_db)):
    return campaign_service.create_campaign_service(db, item)

@router.get("/", response_model=list[CampaignOut])
def list_campaigns(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return campaign_service.get_campaigns_service(db, skip, limit)

@router.get("/{{item_id}}", response_model=CampaignOut)
def get_campaign(item_id: int, db: Session = Depends(get_db)):
    item = campaign_service.get_campaign_service(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return item

@router.put("/{{item_id}}", response_model=CampaignOut)
def update_campaign(item_id: int, data: CampaignUpdate, db: Session = Depends(get_db)):
    return campaign_service.update_campaign_service(db, item_id, data)

@router.delete("/{{item_id}}")
def delete_campaign(item_id: int, db: Session = Depends(get_db)):
    if not campaign_service.delete_campaign_service(db, item_id):
        raise HTTPException(status_code=404, detail="Campaign not found")
    return {{"detail": "Campaign deleted"}}