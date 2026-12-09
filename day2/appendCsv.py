"""Read and create invoices through a CSV-backed API."""
import csv
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
INVOICES_CSV_PATH = Path(__file__).parent / "data" / "invoices.csv"
INVOICE_FIELDS = ["invoice_id", "vendor_name", "amount", "status"]


class Invoice(BaseModel):
    invoice_id: str
    vendor_name: str
    amount: str
    status: str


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


@app.post("/invoices", status_code=201)
def create_invoice(invoice: Invoice) -> list[dict[str, str]]:
    invoices = read_csv(INVOICES_CSV_PATH)
    if any(row["invoice_id"] == invoice.invoice_id for row in invoices):
        raise HTTPException(
            status_code=409,
            detail=f"Invoice {invoice.invoice_id} already exists",
        )

    write_header = INVOICES_CSV_PATH.stat().st_size == 0
    needs_newline = False
    if not write_header:
        with INVOICES_CSV_PATH.open(mode="rb") as file:
            file.seek(-1, 2)
            needs_newline = file.read(1) not in (b"\n", b"\r")

    with INVOICES_CSV_PATH.open(mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=INVOICE_FIELDS)
        if write_header:
            writer.writeheader()
        elif needs_newline:
            file.write("\r\n")
        writer.writerow(invoice.model_dump())

    return read_csv(INVOICES_CSV_PATH)
