
invoices = [
    {"id": "INV-101", "vendor": "ABC Ltd", "amount": 85000},
    {"id": "INV-102", "vendor": "XYZ Corp", "amount": 142500},
    {"id": "INV-103", "vendor": "ABC Ltd", "amount": 550000},
    {"id": "INV-104", "vendor": "Delta Ltd", "amount": 25000},
    {"id": "INV-105", "vendor": "XYZ Corp", "amount": 47500},
    {"id": "INV-106", "vendor": "ABC Ltd", "amount": 120000}
]

total_by_vendor = {}

for invoice in invoices:
    vendor = invoice["vendor"]
    amount = invoice["amount"]
    
    if vendor in total_by_vendor:
        total_by_vendor[vendor] += amount
    else:
        total_by_vendor[vendor] = amount

print("Total Amount by Vendor:")
for vendor, total in total_by_vendor.items():
    print(f"{vendor}: ${total}")