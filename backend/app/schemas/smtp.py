from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SMTPBase(BaseModel):
    name: Optional[str]
    host: str
    port: Optional[int] = 587
    username: str
    password: str
    daily_limit: Optional[int] = 500
    used_today: Optional[int] = 0
    active: Optional[bool] = True

class SMTPCreate(SMTPBase):
    pass

class SMTPUpdate(SMTPBase):
    pass

class SMTPOut(SMTPBase):
    id: int
    last_reset: datetime

    class Config:
        orm_mode = True