from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.db import Base


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)

    message = Column(String, nullable=False)
    risk_level = Column(String, nullable=False, index=True)

    disaster_id = Column(
        Integer,
        ForeignKey("disaster_events.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
        index=True
    )

    # Relationship
    disaster = relationship("DisasterEvent", back_populates="alerts")