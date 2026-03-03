# create_tables.py
from app.models.db import Base, engine
from app.models.user import User
from app.models.location import Location
from app.models.disaster_event import DisasterEvent
from app.models.alert import Alert
from app.models.disaster_report import DisasterReport  # newly created

# This will create all tables based on your current models
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

print("All tables created successfully!")