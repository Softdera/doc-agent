invoice = {
    "vendor": "Northwind Supplies Ltd",
    "number": "INV-1042",
    "total": 1250.00,
    "currency": "USD",
    "paid": False,
}

items = ["pens", "paper", "stapler", "folders"]


def describe(inv):
    return f"{inv['vendor']} billed {inv['total']} {inv['currency']}"


print(describe(invoice))

for item in items:
    print("Item:", item)

print(invoice["paid"])
