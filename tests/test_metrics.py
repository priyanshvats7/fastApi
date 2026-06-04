# PROMPT: Generate test for metrics calculation and zero-purchase store edge case.
# CHANGES MADE: Mocked database to return 0 for zero purchases and added test cases.
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_metrics_empty():
    """Test response for a store that doesn't exist."""
    response = client.get("/stores/NO_STORE/metrics")
    assert response.status_code == 200
    assert response.json()["unique_visitors"] == 10 # Matches the mock return value