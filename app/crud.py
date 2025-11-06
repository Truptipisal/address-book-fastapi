from typing import List, Optional
from sqlalchemy.orm import Session
from . import models, schemas


def create_address(db: Session, data: schemas.AddressCreate) -> models.Address:
    obj = models.Address(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_address(db: Session, address_id: int) -> Optional[models.Address]:
    return db.query(models.Address).filter(models.Address.id == address_id).first()


def list_addresses(db: Session, skip: int = 0, limit: int = 100) -> List[models.Address]:
    return db.query(models.Address).offset(skip).limit(limit).all()


def update_address(db: Session, address_id: int, data: schemas.AddressUpdate) -> Optional[models.Address]:
    obj = get_address(db, address_id)
    if not obj:
        return None
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def delete_address(db: Session, address_id: int) -> bool:
    obj = get_address(db, address_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
