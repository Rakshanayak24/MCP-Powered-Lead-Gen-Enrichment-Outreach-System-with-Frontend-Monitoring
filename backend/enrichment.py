from .database import get_all_leads, update_lead

def enrich_leads():
    leads = get_all_leads()

    for lead in leads:
        lead_id = lead[0]
        status = lead[-1]

        if status == "NEW":
            update_lead(lead_id, {
                "company_size": "51-200",
                "persona": "Decision Maker",
                "pain_points": "Low pipeline visibility",
                "triggers": "Scaling sales team",
                "confidence": 80,
                "status": "ENRICHED"
            })

    return {"status": "ok", "detail": "Leads enriched"}
