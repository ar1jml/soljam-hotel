from fastapi import FastAPI

app = FastAPI(title="Hotel and Restaurant Service")

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "hotel-restaurant-service"
    }