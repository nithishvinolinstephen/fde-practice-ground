# Service layer: reads invoices from the local JSON file.
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "invoices.json"


def get_invoice_by_id(invoice_id):
    """Return the raw invoice record (including address), or None if not found."""
    with open(DATA_FILE, mode="r", encoding="utf-8") as f:
        data = json.load(f)
    for item in data:
        if item["invoice_id"] == invoice_id:
            return item
    return None


def get_address_by_invoice_id(invoice_id):
    """Return the address dict for an invoice, or None if not found."""
    item = get_invoice_by_id(invoice_id)
    return item.get("address") if item else None

#create service layer for creating new invoice including validation
def create_invoice(invoice_data):
    """Create a new invoice record and save it to the JSON file."""
    with open(DATA_FILE, mode="r+", encoding="utf-8") as f:
        data = json.load(f)
        # Check for duplicate invoice_id
        if any(item["invoice_id"] == invoice_data["invoice_id"] for item in data):
            raise ValueError(f"Invoice {invoice_data['invoice_id']} already exists")
        # Append the new invoice
        data.append(invoice_data)
        # Write back to the file
        f.seek(0)
        json.dump(data, f, indent=4)
        f.truncate() 