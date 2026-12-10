from fastapi import FastAPI

from db import engine, Base
from models import RFP
from routers.rfps import router as rfps_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI RFP Evaluation Platform",
    description="Backend API for managing RFPs and vendor evaluations",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to the RFP Evaluation Platform"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(rfps_router)