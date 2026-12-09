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

