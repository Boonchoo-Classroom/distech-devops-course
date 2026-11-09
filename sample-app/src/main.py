import os
from fastapi import FastAPI, status
from pydantic import BaseModel
from typing import Dict

app = FastAPI(
    title="DevOps Sample Service",
    description="A lightweight REST API service designed for DevOps CI/CD training.",
    version="1.0.0",
)

class HealthResponse(BaseModel):
    status: str
    environment: str
    version: str

class MessageResponse(BaseModel):
    message: str
    sender: str

@app.get("/", tags=["General"])
def read_root() -> Dict[str, str]:
    return {
        "message": "Welcome to Software Continuous Development, Integration and Deployment course!",
        "docs_url": "/docs",
        "health_check": "/healthz",
    }

@app.get("/healthz", response_model=HealthResponse, status_code=status.HTTP_200_OK, tags=["Health"])
def health_check():
    """Health check endpoint used by Container Orchestrators and Cloud Run."""
    return HealthResponse(
        status="healthy",
        environment=os.getenv("APP_ENV", "development"),
        version=os.getenv("APP_VERSION", "1.0.0"),
    )

@app.get("/api/v1/hello/{name}", response_model=MessageResponse, tags=["API"])
def say_hello(name: str):
    """Greeting endpoint for testing parameter inputs."""
    return MessageResponse(
        message=f"Hello, {name}! Your CI/CD pipeline is running smoothly.",
        sender="DevOps Bot",
    )
