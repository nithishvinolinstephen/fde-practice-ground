"""The chef: business rules. No SQL, no FastAPI."""

from typing import Optional

import repository


def determine_approval(invoice: dict) -> str:
    vendor = invoice.get("vendor")
    if vendor is None or not str(vendor).strip():
        return "INVALID"
    if invoice["amount"] > 100000:
        return "FINANCE_REVIEW"
    if invoice["amount"] >= 25000:
        return "MANAGER_REVIEW"
    return "STANDARD"


def get_invoices() -> list[dict]:
    return repository.load_invoices()


def get_invoice(invoice_id: str) -> Optional[dict]:
    return repository.find_invoice(invoice_id)


def add_invoice(invoice: dict) -> dict:
    if repository.find_invoice(invoice["invoice_id"]) is not None:
        raise ValueError("Invoice id already exists")
    invoice = {**invoice, "approval": determine_approval(invoice)}
    return repository.add_invoice(invoice)


def delete_invoice(invoice_id: str) -> Optional[dict]:
    return repository.delete_invoice(invoice_id)
