from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CampaignVersionBase(BaseModel):
    pass

class CampaignVersionCreate(CampaignVersionBase):
    pass

class CampaignVersionUpdate(CampaignVersionBase):
    pass

class CampaignVersionOut(CampaignVersionBase):
    id: int

    class Config:
        orm_mode = True