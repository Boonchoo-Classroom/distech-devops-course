from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert data["health_check"] == "/healthz"

def test_health_check():
    response = client.get("/healthz")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "environment" in data
    assert "version" in data

def test_say_hello():
    response = client.get("/api/v1/hello/Alice")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Hello, Alice! Your CI/CD pipeline is running smoothly."
    assert data["sender"] == "DevOps Bot"
