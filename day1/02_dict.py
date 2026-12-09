invoice = {
    "customer": "John Doe",
    "amount": 100.0,
    "status": "unpaid",
    "due_date": "2023-07-31"
    }

print("Invoice Details:")
print(f"Customer: {invoice['customer']}")
print(f"Amount: ${invoice['amount']}")
print(f"Status: {invoice['status']}")
print(f"Due Date: {invoice['due_date']}")

invoice["status"] = "paid"
print("\nUpdated Invoice Details:",invoice["status"])