from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime
from .database import Base


class Address(Base):
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    street = Column(String(300), nullable=True)
    city = Column(String(120), nullable=True, index=True)
    state = Column(String(120), nullable=True)
    country = Column(String(120), nullable=True, index=True)
    postal_code = Column(String(20), nullable=True)
    latitude = Column(Float, nullable=False, index=True)
    longitude = Column(Float, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
