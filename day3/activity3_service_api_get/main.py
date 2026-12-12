# GET /invoices/{invoice_id}          -> invoice with its address
# GET /invoices/{invoice_id}/address  -> only the address
# Data comes from the service layer (local JSON) and is validated with Pydantic.
from fastapi import FastAPI, HTTPException
from pydantic import ValidationError

from model import Address, InvoiceWithAddress
from service import get_invoice_by_id

app = FastAPI()


@app.get("/invoices/{invoice_id}", response_model=InvoiceWithAddress) # get invoice with its address
def get_invoice(invoice_id: str):
    record = get_invoice_by_id(invoice_id)
    if record is None:
        raise HTTPException(status_code=404, detail=f"Invoice {invoice_id} not found")

    try:
        return InvoiceWithAddress(**record)
    except ValidationError as e:
        raise HTTPException(status_code=422, detail=e.errors(include_url=False, include_context=False))


@app.get("/invoices/{invoice_id}/address", response_model=Address) 
def get_address(invoice_id: str):
    record = get_invoice_by_id(invoice_id)
    if record is None:
        raise HTTPException(status_code=404, detail=f"Invoice {invoice_id} not found")

    address = record.get("address")
    if address is None:
        raise HTTPException(status_code=404, detail=f"Address for invoice {invoice_id} not found")

    return address

#add a POST endpoint to create a new invoice
from service import create_invoice

@app.post("/invoices", status_code=201)
def create_new_invoice(invoice_data: InvoiceWithAddress):
    try:
        create_invoice(invoice_data.model_dump())
        return invoice_data
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))