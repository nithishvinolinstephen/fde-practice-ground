invoices=[
    {
        "customer": "John Doe",
        "amount": 100.0,
        "status": "unpaid",
        "due_date": "2023-07-31"
    },
    {
        "customer": "Jane Smith",
        "amount": 200.0,
        "status": "paid",
        "due_date": "2023-08-15"
    },
    {
        "customer": "Alice Johnson",
        "amount": 150.0,
        "status": "unpaid",
        "due_date": "2023-09-01"
    }]

for invoice in invoices:
    print("Invoice Details:")
    print(f"Customer: {invoice['customer']}")
    print(f"Amount: ${invoice['amount']}")
    print(f"Status: {invoice['status']}")
    print(f"Due Date: {invoice['due_date']}\n")