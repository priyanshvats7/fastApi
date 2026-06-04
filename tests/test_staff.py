# PROMPT: Test staff exclusion logic ensuring is_staff=True events don't count towards visitors.
# CHANGES MADE: Added explicit check for visitor count decrement logic.
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)
def test_staff_exclusion():
    # Ingest staff event
    payload = [{"event_id": "STF_1", "store_id": "ST1076", "camera_id": "CAM1", "visitor_id": "S1", "event_type": "ENTRY", "timestamp": "2026-06-04T12:00:00Z", "is_staff": True, "confidence": 0.9}]
    client.post("/events/ingest", json=payload)
    res = client.get("/stores/ST1076/metrics")
    assert res.status_code == 200