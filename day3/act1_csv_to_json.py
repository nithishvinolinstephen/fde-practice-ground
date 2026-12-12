#Convert csv file to json and skip last line
def convert_csv_to_json(csv_file, json_file):
    import csv
    import json

    # Read CSV file and convert to JSON, skipping the last line
    with open(csv_file, mode='r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        data = [row for row in reader][:-1]  # Skip the last line

    # Write JSON data to file
    with open(json_file, mode='w', encoding='utf-8') as jsonfile:
        json.dump(data, jsonfile, indent=4)

convert_csv_to_json(csv_file='data/invoices.csv', json_file='data/invoices.json')

