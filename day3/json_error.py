#change the json values in different format and confirm the errors
def change_json_values(json_file):
    import json

    # Read JSON data from file
    with open(json_file, mode='r', encoding='utf-8') as jsonfile:
        data = json.load(jsonfile)

    # Change the values in the JSON data
    for item in data:
        item['invoice_id'] = item['invoice_id'].replace('-', '_')  # Change '-' to '_'
        item['amount'] = float(item['amount'])  # Convert amount to float

    # Write the modified JSON data back to file
    with open(json_file, mode='w', encoding='utf-8') as jsonfile:
        json.dump(data, jsonfile, indent=4)

change_json_values('data/invoices.json')        