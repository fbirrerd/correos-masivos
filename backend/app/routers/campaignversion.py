from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.campaignversion import CampaignVersionCreate, CampaignVersionUpdate, CampaignVersionOut
from app.services import campaignversion as campaignversion_service
from app.database import SessionLocal

router = APIRouter(prefix="/campaignversions", tags=["CampaignVersions"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CampaignVersionOut)
def create_campaignversion(item: CampaignVersionCreate, db: Session = Depends(get_db)):
    return campaignversion_service.create_campaignversion_service(db, item)

@router.get("/", response_model=list[CampaignVersionOut])
def list_campaignversions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return campaignversion_service.get_campaignversions_service(db, skip, limit)

@router.get("/{{item_id}}", response_model=CampaignVersionOut)
def get_campaignversion(item_id: int, db: Session = Depends(get_db)):
    item = campaignversion_service.get_campaignversion_service(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="CampaignVersion not found")
    return item

@router.put("/{{item_id}}", response_model=CampaignVersionOut)
def update_campaignversion(item_id: int, data: CampaignVersionUpdate, db: Session = Depends(get_db)):
    return campaignversion_service.update_campaignversion_service(db, item_id, data)

@router.delete("/{{item_id}}")
def delete_campaignversion(item_id: int, db: Session = Depends(get_db)):
    if not campaignversion_service.delete_campaignversion_service(db, item_id):
        raise HTTPException(status_code=404, detail="CampaignVersion not found")
    return {{"detail": "CampaignVersion deleted"}}