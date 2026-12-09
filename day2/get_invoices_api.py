"""Read invoices from a CSV file and expose them as JSON."""
import csv
from pathlib import Path

from fastapi import FastAPI, HTTPException

app = FastAPI()
INVOICES_CSV_PATH = Path(__file__).parent / "data" / "invoices.csv"

def read_csv(file_path: Path) -> list[dict[str, str]]:
    with file_path.open(mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)

@app.get("/invoices")
def get_invoices() -> list[dict[str, str]]:
    return read_csv(INVOICES_CSV_PATH)

@app.get("/invoices/{invoice_id}")
def get_invoice(invoice_id: str) -> dict[str, str]:
    invoice = next(
        (row for row in read_csv(INVOICES_CSV_PATH) if row["invoice_id"] == invoice_id),
        None,
    )
    if invoice is None:
        raise HTTPException(status_code=404, detail=f"Invoice {invoice_id} not found")
    return invoice
