from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AdminUserBase(BaseModel):
    pass

class AdminUserCreate(AdminUserBase):
    pass

class AdminUserUpdate(AdminUserBase):
    pass

class AdminUserOut(AdminUserBase):
    id: int

    class Config:
        orm_mode = True