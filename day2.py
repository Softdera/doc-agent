import json

invoice = {
    "vendor": "Northwind Supplies Ltd",
    "number": "INV-1042",
    "total": 1250.00,
    "currency": "USD",
    "paid": False,
}

# 1. Write the dictionary to a JSON file
with open("invoice.json", "w") as f:
    json.dump(invoice, f, indent=2)

# 2. Read it back
with open("invoice.json") as f:
    loaded = json.load(f)

print(loaded["vendor"])
print(loaded["total"] * 2)

# 3. Handle a missing file without crashing
try:
    with open("does_not_exist.json") as f:
        data = json.load(f)
except FileNotFoundError:
    print("That file was not found, so I will carry on.")

# 4. A list of two invoices
invoice2 = {
    "vendor": "Bluebird Logistics",
    "number": "BL-77",
    "total": 980.50,
    "currency": "EUR",
}

invoices = [invoice, invoice2]

with open("invoices.json", "w") as f:
    json.dump(invoices, f, indent=2)

with open("invoices.json") as f:
    loaded_list = json.load(f)

for inv in loaded_list:
    print(inv["vendor"], inv["total"])

print(len(loaded_list))

try:
    with open("broken.json") as f:
        data = json.load(f)
except json.JSONDecodeError:
    print("That file has broken JSON.")
