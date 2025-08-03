from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.campaignrecipient import CampaignRecipientCreate, CampaignRecipientUpdate, CampaignRecipientOut
from app.services import campaignrecipient as campaignrecipient_service
from app.database import SessionLocal

router = APIRouter(prefix="/campaignrecipients", tags=["CampaignRecipients"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CampaignRecipientOut)
def create_campaignrecipient(item: CampaignRecipientCreate, db: Session = Depends(get_db)):
    return campaignrecipient_service.create_campaignrecipient_service(db, item)

@router.get("/", response_model=list[CampaignRecipientOut])
def list_campaignrecipients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return campaignrecipient_service.get_campaignrecipients_service(db, skip, limit)

@router.get("/{{item_id}}", response_model=CampaignRecipientOut)
def get_campaignrecipient(item_id: int, db: Session = Depends(get_db)):
    item = campaignrecipient_service.get_campaignrecipient_service(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="CampaignRecipient not found")
    return item

@router.put("/{{item_id}}", response_model=CampaignRecipientOut)
def update_campaignrecipient(item_id: int, data: CampaignRecipientUpdate, db: Session = Depends(get_db)):
    return campaignrecipient_service.update_campaignrecipient_service(db, item_id, data)

@router.delete("/{{item_id}}")
def delete_campaignrecipient(item_id: int, db: Session = Depends(get_db)):
    if not campaignrecipient_service.delete_campaignrecipient_service(db, item_id):
        raise HTTPException(status_code=404, detail="CampaignRecipient not found")
    return {{"detail": "CampaignRecipient deleted"}}