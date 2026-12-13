"""The thin waiter: HTTP in, HTTP out."""

import psycopg
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

import service
from models import Invoice, InvoiceIn

app = FastAPI()


@app.exception_handler(psycopg.Error)
def database_error(request, exc):
    return JSONResponse(status_code=500, content={"detail": "Database error"})


@app.get("/invoices", response_model=list[Invoice])
def read_invoices():
    return service.get_invoices()


@app.get("/invoices/{invoice_id}", response_model=Invoice)
def read_invoice(invoice_id: str):
    invoice = service.get_invoice(invoice_id)
    if invoice is None:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice


@app.post("/invoices", response_model=Invoice)
def create_invoice(invoice: InvoiceIn):
    try:
        return service.add_invoice(invoice.model_dump())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/invoices/{invoice_id}", response_model=Invoice)
def delete_invoice(invoice_id: str):
    invoice = service.delete_invoice(invoice_id)
    if invoice is None:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice
