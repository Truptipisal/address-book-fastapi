import logging
import math
import sys
from pathlib import Path
from typing import List
try:
    from fastapi import FastAPI, Depends, HTTPException, Query
    from fastapi.responses import RedirectResponse
except ModuleNotFoundError as e:
    raise ModuleNotFoundError(
        "FastAPI is not installed in the current interpreter. Activate the project venv and install requirements:\n"
        ".\\.venv\\Scripts\\Activate.ps1 && pip install -r requirements.txt"
    ) from e
from sqlalchemy.orm import Session

if __package__ in (None, ""):
    sys.path.append(str(Path(__file__).resolve().parents[1]))
    from app.database import Base, engine, get_db
    from app import models, schemas, crud
else:
    from .database import Base, engine, get_db
    from . import models, schemas, crud

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger("address-book")

app = FastAPI(title="Address Book API")

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return RedirectResponse(url="/docs", status_code=307)


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371.0
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c


@app.post("/addresses", response_model=schemas.AddressOut, status_code=201)
def create_address(payload: schemas.AddressCreate, db: Session = Depends(get_db)):
    logger.info("Creating address: %s", payload.name)
    return crud.create_address(db, payload)


@app.get("/addresses/{address_id}", response_model=schemas.AddressOut)
def get_address(address_id: int, db: Session = Depends(get_db)):
    obj = crud.get_address(db, address_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Address not found")
    return obj


@app.get("/addresses", response_model=List[schemas.AddressOut])
def list_addresses(skip: int = 0, limit: int = Query(100, le=1000), db: Session = Depends(get_db)):
    return crud.list_addresses(db, skip=skip, limit=limit)


@app.put("/addresses/{address_id}", response_model=schemas.AddressOut)
def update_address(address_id: int, payload: schemas.AddressUpdate, db: Session = Depends(get_db)):
    logger.info("Updating address id=%s", address_id)
    obj = crud.update_address(db, address_id, payload)
    if not obj:
        raise HTTPException(status_code=404, detail="Address not found")
    return obj


@app.delete("/addresses/{address_id}", status_code=204)
def delete_address(address_id: int, db: Session = Depends(get_db)):
    logger.info("Deleting address id=%s", address_id)
    ok = crud.delete_address(db, address_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Address not found")
    return None


@app.get("/addresses/nearby", response_model=List[schemas.AddressOut])
def nearby_addresses(
    lat: float = Query(ge=-90, le=90),
    lon: float = Query(ge=-180, le=180),
    distance_km: float = Query(gt=0, le=20000),
    db: Session = Depends(get_db),
):
    all_addrs = crud.list_addresses(db, skip=0, limit=10000)
    result = []
    for a in all_addrs:
        d = haversine_km(lat, lon, a.latitude, a.longitude)
        if d <= distance_km:
            result.append(a)
    logger.info("Nearby search center=(%s,%s) radius=%skm matches=%s", lat, lon, distance_km, len(result))
    return result
