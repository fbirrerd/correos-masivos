from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class EmailTrackingBase(BaseModel):
    pass

class EmailTrackingCreate(EmailTrackingBase):
    pass

class EmailTrackingUpdate(EmailTrackingBase):
    pass

class EmailTrackingOut(EmailTrackingBase):
    id: int

    class Config:
        orm_mode = True