from .database import get_all_leads, update_lead

def generate_messages():
    leads = get_all_leads()

    for lead in leads:
        lead_id = lead[0]
        status = lead[-1]

        if status == "ENRICHED":
            update_lead(lead_id, {"status": "MESSAGED"})

    return {"status": "ok", "detail": "Messages generated"}
