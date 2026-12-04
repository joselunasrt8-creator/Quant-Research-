from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_is_research_only():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["mode"] == "research_only"


def test_demo_scanner_is_explicitly_labelled():
    response = client.get("/api/scanner/demo")
    assert response.status_code == 200
    assert response.json()["dataset_status"] == "DEMO"
    assert all(row["data_status"] == "DEMO" for row in response.json()["rows"])
