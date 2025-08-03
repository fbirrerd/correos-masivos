from sqlalchemy.orm import Session
from app.models.adminuser import AdminUser
from app.schemas.adminuser import AdminUserCreate, AdminUserUpdate

def create_adminuser(db: Session, data: AdminUserCreate):
    item = AdminUser(**data.dict())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_adminusers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(AdminUser).offset(skip).limit(limit).all()

def get_adminuser(db: Session, item_id: int):
    return db.query(AdminUser).filter(AdminUser.id == item_id).first()

def update_adminuser(db: Session, item_id: int, data: AdminUserUpdate):
    item = get_adminuser(db, item_id)
    if not item:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item

def delete_adminuser(db: Session, item_id: int):
    item = get_adminuser(db, item_id)
    if item:
        db.delete(item)
        db.commit()
        return True
    return False