"""The storekeeper, now backed by PostgreSQL instead of a JSON file.

Same job as before: read and write rows, apply no business rules.
Table: invoices (invoice_id, vendor, amount, status, approval)
"""

import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()

COLUMNS = "invoice_id, vendor, amount, status, approval"


def _connect():
    return psycopg.connect(os.getenv("DATABASE_URL"), row_factory=dict_row)


def load_invoices() -> list[dict]:
    with _connect() as conn:
        with conn.cursor() as cur:
            cur.execute(f"SELECT {COLUMNS} FROM invoices ORDER BY invoice_id")
            return cur.fetchall()


def find_invoice(invoice_id: str) -> dict | None:
    with _connect() as conn:
        with conn.cursor() as cur:
            cur.execute(
                f"SELECT {COLUMNS} FROM invoices WHERE invoice_id = %s",
                (invoice_id,),
            )
            return cur.fetchone()


def add_invoice(invoice: dict) -> dict:
    with _connect() as conn:
        with conn.cursor() as cur:
            cur.execute(
                f"INSERT INTO invoices ({COLUMNS}) VALUES (%s, %s, %s, %s, %s) "
                f"RETURNING {COLUMNS}",
                (
                    invoice["invoice_id"],
                    invoice.get("vendor"),
                    invoice["amount"],
                    invoice.get("status", "PENDING"),
                    invoice.get("approval"),
                ),
            )
            return cur.fetchone()


def delete_invoice(invoice_id: str) -> dict | None:
    with _connect() as conn:
        with conn.cursor() as cur:
            cur.execute(
                f"DELETE FROM invoices WHERE invoice_id = %s RETURNING {COLUMNS}",
                (invoice_id,),
            )
            return cur.fetchone()
