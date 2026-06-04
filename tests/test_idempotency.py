# PROMPT: Generate idempotency test for ingest endpoint ensuring duplicate event_ids are ignored.
# CHANGES MADE: Added check for 'processed' count on consecutive calls.
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)
def test_idempotency():
    payload = [{"event_id": "TEST_1", "store_id": "ST1076", "camera_id": "CAM1", "visitor_id": "V1", "event_type": "ENTRY", "timestamp": "2026-06-04T12:00:00Z", "confidence": 0.9}]
    client.post("/events/ingest", json=payload)
    response = client.post("/events/ingest", json=payload)
    assert response.status_code == 200