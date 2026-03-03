from fastapi import FastAPI
from sqlalchemy import text

from app.models.db import engine, Base
from app.models.mongo import mongo_db

# import models so SQLAlchemy registers tables
import app.models.location
import app.models.disaster_event
import app.models.alert
import app.models.user

from app.api.disasters import router as disaster_router


app = FastAPI()

#  create tables
Base.metadata.create_all(bind=engine)

#  register routers
app.include_router(disaster_router)


@app.get("/")
def root():
    return {"message": "Disaster Response Backend Running"}


@app.get("/db-test")
def test_db():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            return {
                "status": "success",
                "database": "connected",
                "result": [row[0] for row in result]
            }
    except Exception as e:
        return {
            "status": "error",
            "details": str(e)
        }


@app.get("/mongo-test")
async def mongo_test():
    try:
        result = await mongo_db.test_collection.insert_one({"test": "ok"})
        return {
            "status": "success",
            "mongo_inserted_id": str(result.inserted_id)
        }
    except Exception as e:
        return {
            "status": "error",
            "details": str(e)
        }
