from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.models.db import SessionLocal
from app.models.disaster_event import DisasterEvent
from app.models.location import Location  # import Location model

from app.schemas.disaster import DisasterCreate, DisasterResponse
from app.services.risk_engine import calculate_risk

router = APIRouter(prefix="/disasters", tags=["Disasters"])

# DB session dependency
def get_db():
    db = SessionLocal() 
    try:
        yield db
    finally:
        db.close()


# Create disaster endpoint
@router.post("/", response_model=DisasterResponse)
def create_disaster(data: DisasterCreate, db: Session = Depends(get_db)):

    # 1️⃣ Create location first
    location = Location(
        latitude=data.latitude,
        longitude=data.longitude
    )
    db.add(location)
    db.commit()
    db.refresh(location)  # get location.id

    # 2️⃣ Calculate risk
    risk = calculate_risk(data.severity)

    # 3️⃣ Create DisasterEvent with location_id
    disaster = DisasterEvent(
        disaster_type=data.disaster_type,
        severity=data.severity,
        description=data.description,
        risk_score=risk,
        location_id=location.id
    )
    db.add(disaster)
    db.commit()
    db.refresh(disaster)

    # 4️⃣ Return response
    return DisasterResponse(
        id=disaster.id,
        title=data.title,  # keep title in response (even if not stored in DB)
        description=disaster.description,
        disaster_type=disaster.disaster_type,
        severity=disaster.severity,
        latitude=location.latitude,
        longitude=location.longitude,
        risk_score=disaster.risk_score,
        created_at=disaster.timestamp  # from DisasterEvent
    )
