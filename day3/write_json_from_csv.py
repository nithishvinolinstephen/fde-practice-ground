# write JSON data from CSV file
def write_json_from_csv(csv_file, json_file):
    import csv
    import json

    # Read CSV file and convert to JSON
    with open(csv_file, mode='r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        data = [row for row in reader]

    # Write JSON data to file
    with open(json_file, mode='w', encoding='utf-8') as jsonfile:
        json.dump(data, jsonfile, indent=4)

    write_json_from_csv(csv_file='data/invoices.csv', json_file='data/invoices.json')