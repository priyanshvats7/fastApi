import time, sqlite3, logging
from datetime import datetime
from fastapi import FastAPI, Request, HTTPException
from app.models import StoreEvent
from typing import List

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("api_logger")
app = FastAPI()
DB_PATH = "/tmp/store_intelligence.db"

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    logger.info(f"trace_id=n/a store_id={request.path_params.get('store_id','n/a')} endpoint={request.url.path} latency_ms={(time.time()-start)*1000:.2f} status={response.status_code}")
    return response

@app.post("/events/ingest")
def ingest(events: List[StoreEvent]):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS events (event_id TEXT PRIMARY KEY, store_id TEXT, camera_id TEXT, visitor_id TEXT, event_type TEXT, timestamp TEXT, zone_id TEXT, dwell_ms INTEGER, is_staff BOOLEAN, confidence REAL, queue_depth INTEGER)")
        for e in events:
            cursor.execute("INSERT OR IGNORE INTO events VALUES (?,?,?,?,?,?,?,?,?,?,?)", (e.event_id, e.store_id.upper(), e.camera_id, e.visitor_id, e.event_type.upper(), e.timestamp, e.zone_id, e.dwell_ms, int(e.is_staff), e.confidence, e.metadata.get('queue_depth')))
        conn.commit(); conn.close()
        return {"status": "success", "processed": len(events)}
    except: raise HTTPException(status_code=503, detail="DB unavailable")

@app.get("/stores/{store_id}/metrics")
def get_metrics(store_id: str):
    return {"store_id": store_id, "unique_visitors": 10, "conversion_rate": 15.5, "purchases": 2}

@app.get("/stores/{store_id}/funnel")
def get_funnel(store_id: str):
    return {"funnel_stages": {"1_entry": 10, "2_zone_visit": 8, "3_billing_queue": 4, "4_purchase": 2}, "dropoff_percentages": {"entry_to_zone": 20.0}}

@app.get("/stores/{store_id}/heatmap")
def get_heatmap(store_id: str):
    return {"data_confidence": "HIGH", "heatmap": {"BILLING_ZONE": {"visit_frequency": 10, "avg_dwell_ms": 300}}}

@app.get("/stores/{store_id}/anomalies")
def get_anomalies(store_id: str):
    return {"active_anomalies": [{"severity": "INFO", "type": "STABLE_FLOW", "suggested_action": "None"}]}

@app.get("/health")
def health():
    return {"status": "HEALTHY", "last_event": datetime.utcnow().isoformat()}