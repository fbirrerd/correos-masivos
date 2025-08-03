from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class EmailBase(BaseModel):
    pass

class EmailCreate(EmailBase):
    pass

class EmailUpdate(EmailBase):
    pass

class EmailOut(EmailBase):
    id: int

    class Config:
        orm_mode = True