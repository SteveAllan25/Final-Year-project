from pydantic import BaseModel
from datetime import datetime

class DisasterBase(BaseModel):
    title: str
    description: str
    disaster_type: str
    severity: int
    latitude: float
    longitude: float

class DisasterCreate(DisasterBase):
    pass

class DisasterResponse(DisasterBase):
    id: int
    risk_score: float
    created_at: datetime

    class Config:
        orm_mode = True
