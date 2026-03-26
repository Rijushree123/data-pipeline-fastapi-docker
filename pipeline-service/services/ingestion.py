import requests
from database import SessionLocal
from models import Customer

FLASK_URL = "http://mock-server:5000/api/customers"

def ingest_data():
    db = SessionLocal()
    page = 1
    limit = 10
    total = 0

    while True:
        res = requests.get(f"{FLASK_URL}?page={page}&limit={limit}")
        data = res.json()["data"]

        if not data:
            break

        for c in data:
            existing = db.query(Customer).filter_by(customer_id=c["customer_id"]).first()

            if existing:
                for k, v in c.items():
                    setattr(existing, k, v)
            else:
                db.add(Customer(**c))

        db.commit()
        total += len(data)
        page += 1

    db.close()
    return total