import repository
import service

def get_invoices():
    try:
        invoices = repository.load_invoices()
        return invoices
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def add_invoice(invoice: dict):
    try:
        repository.add_invoice(invoice)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def add_invoice(invoice: dict):
    try:
        repository.add_invoice(invoice)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

