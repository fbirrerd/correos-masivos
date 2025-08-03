from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CampaignRecipientBase(BaseModel):
    pass

class CampaignRecipientCreate(CampaignRecipientBase):
    pass

class CampaignRecipientUpdate(CampaignRecipientBase):
    pass

class CampaignRecipientOut(CampaignRecipientBase):
    id: int

    class Config:
        orm_mode = True