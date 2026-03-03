from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.db import Base


class DisasterEvent(Base):
    __tablename__ = "disaster_events"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False, index=True)
    disaster_type = Column(String, nullable=False, index=True)

    severity = Column(Float, nullable=False)
    description = Column(String, nullable=True)

    location_id = Column(
        Integer,
        ForeignKey("locations.id", ondelete="CASCADE"),
        nullable=False
    )

    timestamp = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
        index=True
    )

    risk_score = Column(Float, nullable=False, index=True)

    # Relationships
    location = relationship("Location", back_populates="events")
    alerts = relationship("Alert", back_populates="disaster", cascade="all, delete")
    reports = relationship("DisasterReport", back_populates="event")