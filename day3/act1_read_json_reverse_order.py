#read the json file in reverse order
def read_json_reverse_order(json_file):
    import json

    # Read JSON data from file
    with open(json_file, mode='r', encoding='utf-8') as jsonfile:
        data = json.load(jsonfile)

    # Reverse the order of the data
    reversed_data = data[::-1]

    # Print the reversed data
    for item in reversed_data:
        print(item)

read_json_reverse_order('data/invoices.json')