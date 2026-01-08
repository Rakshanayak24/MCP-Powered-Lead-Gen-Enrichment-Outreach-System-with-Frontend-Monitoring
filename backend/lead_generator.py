from faker import Faker
import random
from .database import insert_lead

fake = Faker()

industries_roles = {
    "Tech": ["CTO", "VP Engineering", "Data Lead"],
    "Healthcare": ["Medical Director", "VP Operations"],
    "Finance": ["CFO", "Compliance Lead"],
    "Retail": ["Operations Manager", "Category Lead"]
}

def generate_leads(count=200, seed=None):
    if seed:
        random.seed(seed)
        Faker.seed(seed)

    for _ in range(count):
        industry = random.choice(list(industries_roles.keys()))
        role = random.choice(industries_roles[industry])
        company = fake.company()

        lead = {
            "full_name": fake.name(),
            "company_name": company,
            "role": role,
            "industry": industry,
            "website": f"https://{company.replace(' ', '').lower()}.com",
            "email": f"{fake.first_name().lower()}@{company.replace(' ', '').lower()}.com",
            "linkedin": f"https://linkedin.com/in/{fake.user_name()}",
            "country": fake.country()
        }
        insert_lead(lead)

    return {"status": "ok", "detail": f"{count} leads generated"}
