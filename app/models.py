from typing import Optional, Dict, Any
from pydantic import BaseModel

class StoreEvent(BaseModel):
    event_id: Optional[str] = "gen-uuid"
    store_id: Optional[str] = "ST1076"
    camera_id: Optional[str] = "CAM1"
    visitor_id: Optional[str] = "VISITOR1"
    event_type: str
    timestamp: Optional[str] = "2026-06-04T12:00:00Z"
    zone_id: Optional[str] = None
    dwell_ms: Optional[int] = 0
    is_staff: bool = False
    confidence: Optional[float] = 1.0
    metadata: Optional[Dict[str, Any]] = {"queue_depth": 0}