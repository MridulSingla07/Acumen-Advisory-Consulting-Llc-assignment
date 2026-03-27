import os
import requests
from sqlalchemy.orm import Session
from models.customer import Customer

FLASK_BASE_URL = os.getenv("FLASK_BASE_URL", "http://mock-server:5000")


def fetch_all_customers():
    all_customers = []
    page = 1
    limit = 10

    while True:
        response = requests.get(f"{FLASK_BASE_URL}/api/customers", params={"page": page, "limit": limit})
        response.raise_for_status()
        body = response.json()
        data = body["data"]
        all_customers.extend(data)
        if len(all_customers) >= body["total"]:
            break
        page += 1

    return all_customers


def upsert_customers(db: Session, customers: list):
    for c in customers:
        existing = db.get(Customer, c["customer_id"])
        if existing:
            existing.first_name = c["first_name"]
            existing.last_name = c["last_name"]
            existing.email = c["email"]
            existing.phone = c.get("phone")
            existing.address = c.get("address")
            existing.date_of_birth = c.get("date_of_birth")
            existing.account_balance = c.get("account_balance")
            existing.created_at = c.get("created_at")
        else:
            db.add(Customer(
                customer_id=c["customer_id"],
                first_name=c["first_name"],
                last_name=c["last_name"],
                email=c["email"],
                phone=c.get("phone"),
                address=c.get("address"),
                date_of_birth=c.get("date_of_birth"),
                account_balance=c.get("account_balance"),
                created_at=c.get("created_at"),
            ))
    db.commit()
    return len(customers)
