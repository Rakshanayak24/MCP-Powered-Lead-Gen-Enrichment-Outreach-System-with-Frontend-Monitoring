from .database import get_all_leads, update_lead
import random
import csv
import os

CSV_FILE = "data/outreach_log.csv"

def send_outreach(dry_run=True, rate_limit=10):
    leads = get_all_leads()
    results = []

    for lead in leads:
        lead_id = lead[0]
        status = lead[-1]

        if status == "MESSAGED":
            final = "SENT" if random.random() > 0.2 else "FAILED"

            # Update SQLite DB
            update_lead(lead_id, {"status": final})

            # Save to CSV
            results.append({
                "lead_id": lead_id,
                "name": lead[1],
                "email": lead[6],
                "status": final
            })

    if results:
        os.makedirs("data", exist_ok=True)
        with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)

    return {"status": "ok", "detail": f"Outreach completed for {len(results)} leads"}
