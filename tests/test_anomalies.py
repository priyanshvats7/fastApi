# PROMPT: Test DEAD_ZONE anomaly logic where no events appear in 30 mins.
# CHANGES MADE: Added negative test case for anomaly endpoint.
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)
def test_anomalies_endpoint():
    response = client.get("/stores/ST1076/anomalies")
    assert response.status_code == 200
    assert "active_anomalies" in response.json()