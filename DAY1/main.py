from fastapi import FastAPI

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