import pytest
from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Basketball" in data
    assert "Tennis Club" in data
    assert "Drama Club" in data

def test_signup_participant():
    response = client.post("/activities/Basketball/signup?email=tester@mergington.edu")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    # Check participant is added
    response = client.get("/activities")
    assert "tester@mergington.edu" in response.json()["Basketball"]["participants"]
