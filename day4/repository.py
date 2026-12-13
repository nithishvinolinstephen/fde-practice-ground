import json
import os
data_file = "data/invoices.json"

def load_invoices() -> list[dict]:
    if not os.path.exists(data_file):
        return []
    with open(data_file, "r", encoding="utf-8") as f:
        return json.load(f)

def save_invoices(invoices: list[dict]) -> None:
    os.makedirs(os.path.dirname(data_file), exist_ok=True)
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(invoices, f, indent=2)

def add_invoice(invoice: dict) -> None:
    invoices = load_invoices()
    invoices.append(invoice)
    save_invoices(invoices)
