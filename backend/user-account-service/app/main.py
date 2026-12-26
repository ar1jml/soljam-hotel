from fastapi import FastAPI

app = FastAPI(title="User and Account Service")

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "user-account-service"
    }