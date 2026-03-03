from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from app.models.db import Base


class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)

    county = Column(String, index=True, nullable=False)
    sub_county = Column(String)
    ward = Column(String)

    # Use Float instead of String
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    # Relationships
    reports = relationship("DisasterReport", back_populates="location")
    events = relationship("DisasterEvent", back_populates="location")