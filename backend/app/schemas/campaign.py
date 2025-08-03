from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CampaignBase(BaseModel):
    client_id: int
    title: Optional[str]
    subject: Optional[str]
    html_file: Optional[str]
    xml_file: Optional[str]
    scheduled_at: Optional[datetime]
    sent: Optional[bool] = False

class CampaignCreate(CampaignBase):
    pass

class CampaignUpdate(CampaignBase):
    pass

class CampaignOut(CampaignBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True