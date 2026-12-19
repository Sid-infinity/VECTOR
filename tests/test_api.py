from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "operational"

def test_projectile_api():
    response = client.post("/api/projectile",json={"speed":20,"angle_deg":45})
    assert response.status_code == 200
    assert response.json()["range"] > 0

def test_invalid_projectile_request():
    response = client.post("/api/projectile",json={"speed":-1,"angle_deg":45})
    assert response.status_code == 422
