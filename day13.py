import csv
import json

FIELDS = ["vendor", "invoice_number", "date", "total", "currency"]


def clean(field, value):
    """Make expected and actual values comparable. Empty becomes None."""
    if value is None:
        return None
    text = str(value).strip()
    if text == "":
        return None
    if field in ("vendor", "invoice_number"):
        return " ".join(text.split()).casefold()
    if field == "date":
        return text[:10]
    if field == "total":
        try:
            return round(float(text.replace(",", "")), 2)
        except ValueError:
            return text
    if field == "currency":
        return text.upper()
    return text


def show(value):
    return "(empty)" if value is None else str(value)


with open("testset/answer_key.csv", newline="") as f:
    key = {row["file"]: row for row in csv.DictReader(f)}

with open("output/day12_results.json") as f:
    results = {r["file"]: r for r in json.load(f)}

correct = {field: 0 for field in FIELDS}
invented = 0        # expected empty, model gave a value
missed = 0          # expected a value, model gave empty
mistakes = []
report = []

for name in sorted(key):
    row = key[name]
    result = results.get(name)
    data = (result or {}).get("data") or {}
    line = {"file": name, "status": (result or {}).get(
        "status", "MISSING"), "fields": {}}

    for field in FIELDS:
        expected = clean(field, row[field])
        actual = clean(field, data.get(field))
        good = expected == actual
        line["fields"][field] = good
        if good:
            correct[field] += 1
        else:
            if expected is None:
                invented += 1
            elif actual is None:
                missed += 1
            mistakes.append((name, field, show(expected), show(actual)))
    report.append(line)

total_files = len(key)
print(f"{'file':12} {'status':8} " + " ".join(f"{f[:8]:>9}" for f in FIELDS))
for line in report:
    marks = " ".join(
        f"{'ok' if line['fields'][f] else 'WRONG':>9}" for f in FIELDS)
    print(f"{line['file']:12} {line['status']:8} {marks}")

print("\nAccuracy per field:")
for field in FIELDS:
    print(
        f"  {field:15} {correct[field]}/{total_files}  ({correct[field] / total_files:.0%})")

all_cells = total_files * len(FIELDS)
all_correct = sum(correct.values())
print(
    f"\nOverall: {all_correct}/{all_cells} fields correct ({all_correct / all_cells:.0%})")
print(f"Invented a value that should be empty: {invented}")
print(f"Left empty a value that existed:      {missed}")

if mistakes:
    print("\nEvery mistake:")
    for name, field, expected, actual in mistakes:
        print(f"  {name}  {field}: expected {expected}  |  got {actual}")

with open("output/day13_report.json", "w") as f:
    json.dump({"per_field": correct, "files": total_files,
              "mistakes": mistakes}, f, indent=2)
print("\nSaved to output/day13_report.json")
