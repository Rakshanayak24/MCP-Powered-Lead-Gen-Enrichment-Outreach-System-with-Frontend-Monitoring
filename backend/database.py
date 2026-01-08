import sqlite3
import os
from typing import Dict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "leads.db")

os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT,
    company_name TEXT,
    role TEXT,
    industry TEXT,
    website TEXT,
    email TEXT,
    linkedin TEXT,
    country TEXT,
    company_size TEXT,
    persona TEXT,
    pain_points TEXT,
    triggers TEXT,
    confidence INTEGER,
    status TEXT
)
""")
conn.commit()


def insert_lead(lead: Dict):
    cursor.execute("""
    INSERT INTO leads (
        full_name, company_name, role, industry,
        website, email, linkedin, country, status
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        lead["full_name"], lead["company_name"], lead["role"],
        lead["industry"], lead["website"], lead["email"],
        lead["linkedin"], lead["country"], "NEW"
    ))
    conn.commit()


def update_lead(lead_id: int, updates: Dict):
    fields = ", ".join([f"{k}=?" for k in updates])
    values = list(updates.values()) + [lead_id]
    cursor.execute(f"UPDATE leads SET {fields} WHERE id=?", values)
    conn.commit()


def get_all_leads():
    cursor.execute("SELECT * FROM leads")
    return cursor.fetchall()


def get_metrics():
    cursor.execute("SELECT COUNT(*) FROM leads")
    total = cursor.fetchone()[0]

    metrics = {}
    for status in ["NEW", "ENRICHED", "MESSAGED", "SENT", "FAILED"]:
        cursor.execute("SELECT COUNT(*) FROM leads WHERE status=?", (status,))
        metrics[status.lower()] = cursor.fetchone()[0]

    return {"total": total, **metrics}
