from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class EmailLogBase(BaseModel):
    pass

class EmailLogCreate(EmailLogBase):
    pass

class EmailLogUpdate(EmailLogBase):
    pass

class EmailLogOut(EmailLogBase):
    id: int

    class Config:
        orm_mode = True