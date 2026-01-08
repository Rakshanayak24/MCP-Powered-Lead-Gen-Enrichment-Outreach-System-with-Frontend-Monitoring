from fastapi import FastAPI
from pydantic import BaseModel

from .lead_generator import generate_leads
from .enrichment import enrich_leads
from .messaging import generate_messages
from .outreach import send_outreach
from .database import get_metrics, get_all_leads

app = FastAPI()

@app.post("/tools/generate_leads")
def api_generate_leads(payload: dict):
    return generate_leads(
        payload.get("count", 200),
        payload.get("seed")
    )

@app.post("/tools/enrich_leads")
def api_enrich():
    return enrich_leads()

@app.post("/tools/generate_messages")
def api_messages():
    return generate_messages()

class OutreachPayload(BaseModel):
    dry_run: bool = True
    rate_limit: int = 10

@app.post("/tools/send_outreach")
def api_outreach(payload: OutreachPayload):
    return send_outreach(payload.dry_run, payload.rate_limit)

@app.get("/tools/get_metrics")
def api_metrics():
    return get_metrics()

@app.get("/tools/get_leads")
def api_leads():
    return get_all_leads()
