invoices = [
    {"id": "INV-101", "vendor": "ABC Ltd", "amount": 85000},
    {"id": "INV-102", "vendor": "XYZ Corp", "amount": 142500},
    {"id": "INV-103", "vendor": "ABC Ltd", "amount": 550000},
    {"id": "INV-104", "vendor": "Delta Ltd", "amount": 25000},
    {"id": "INV-105", "vendor": "XYZ Corp", "amount": 47500},
    {"id": "INV-106", "vendor": "ABC Ltd", "amount": 120000}
]
def get_approver(amount):
    if amount > 500000:
        return "Finance Controller"
    elif amount > 100000:
        return "Manager"
    else:
        return "Standard Process"
    
def process_invoices(invoices):
    escalated = []
    for invoice in invoices:
        amount = invoice["amount"]
        
        approver = get_approver(amount)
        invoice["approver"] = approver
        print(f"{invoice['id']} -> {approver}")    
        if approver != "Standard Process":
            escalated.append(invoice["id"])

    print(escalated)
    print(len(escalated))
process_invoices(invoices)