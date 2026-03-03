from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.db import Base


class DisasterReport(Base):
    __tablename__ = "disaster_reports"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False, index=True)
    hazard_type = Column(String, nullable=False, index=True)

    description = Column(String)
    severity = Column(Float, nullable=False)

    image_url = Column(String)

    timestamp = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
        index=True
    )

    # 🔗 Foreign Keys
    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    location_id = Column(
        Integer,
        ForeignKey("locations.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    event_id = Column(
        Integer,
        ForeignKey("disaster_events.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )

    #  Relationships
    user = relationship("User", back_populates="reports")
    location = relationship("Location", back_populates="reports")
    event = relationship("DisasterEvent", back_populates="reports")