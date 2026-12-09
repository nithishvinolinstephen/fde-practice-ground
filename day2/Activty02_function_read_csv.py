def read_csv(file_path):
    """
    Reads a CSV file and returns a list of dictionaries representing the rows.
    
    Args:
        file_path (str): The path to the CSV file.
        """
    import csv

    data = []
    with open(file_path, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data

print(read_csv("data/invoices.csv"))

def read_csv1(file_path):
    """
    those records with amount > 50000 and from vendor having character 's' in the name 
    - sum the amount and return it
    - handle the try except to avoid any blank or invalid values
    - print the sum outside the function
        """
    import csv

    total_amount = 0
    with open(file_path, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                amount = float(row['amount'])
                vendor = row['vendor']
                if amount > 50000 and 's' in vendor.lower():
                    total_amount += amount
            except (ValueError, KeyError):
                continue  # Skip rows with invalid or missing data
    return total_amount
print(read_csv1("data/invoices.csv"))
