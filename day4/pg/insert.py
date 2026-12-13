import os
from dotenv import load_dotenv

load_dotenv()

database_url = os.getenv("DATABASE_URL")

import psycopg
invoice = {
    "invoice_id": "INV-104",
    "vendor_name": "ABC Ltd",
    "amount": 130500,
    "status": "PENDING",
    "approval": "FINANCE_REVIEW"
}

with psycopg.connect(database_url) as conn:
    with conn.cursor() as cur:
        cur.execute(
            "INSERT INTO invoices (invoice_id, vendor, amount, status, approval) VALUES (%s, %s, %s, %s, %s) RETURNING *",
            (invoice["invoice_id"], invoice["vendor_name"], invoice["amount"], invoice["status"], invoice["approval"])
        )
        row = cur.fetchone()
        conn.commit()
        print("Invoice inserted successfully!")

if row:
    print("Inserted invoice:", row)
else:
    print("No invoice was inserted.")