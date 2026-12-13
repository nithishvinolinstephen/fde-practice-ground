from fastapi import FastAPI, HTTPException

import repository
import service
from models import Invoice

app = FastAPI()

@app.get("/invoices", response_model=list[Invoice])
def read_invoices():
    return service.get_invoices()

@app.post("/invoices", response_model=Invoice)
def create_invoice(invoice: Invoice):
    service.add_invoice(invoice.dict())
    return invoice