import csv
import json
import time
from pathlib import Path

from extractor import extract_file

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


# Step 1: run the extractor on every PDF in testset/
Path("output").mkdir(exist_ok=True)
results = {}
for pdf in sorted(Path("testset").glob("*.pdf")):
    results[pdf.name] = extract_file(str(pdf))
    print(f"extracted {pdf.name}: {results[pdf.name]['status']}")
    time.sleep(4)

with open("output/day14_results.json", "w") as f:
    json.dump(list(results.values()), f, indent=2, default=str)

# Step 2: score against the answer key
with open("testset/answer_key.csv", newline="") as f:
    key = {row["file"]: row for row in csv.DictReader(f)}

correct = {field: 0 for field in FIELDS}
invented = 0
missed = 0
status_right = 0
mistakes = []

print()
print(f"{'file':12} {'got':9} {'wanted':9} " + " ".join(f"{f[:8]:>9}" for f in FIELDS))
for name in sorted(key):
    row = key[name]
    result = results.get(name, {})
    data = result.get("data") or {}
    got_status = result.get("status", "MISSING")
    want_status = row.get("expected_status") or "OK"
    if got_status == want_status:
        status_right += 1
    else:
        mistakes.append((name, "status", want_status, got_status))

    marks = []
    for field in FIELDS:
        expected = clean(field, row[field])
        actual = clean(field, data.get(field))
        if expected == actual:
            correct[field] += 1
            marks.append("ok")
        else:
            marks.append("WRONG")
            if expected is None:
                invented += 1
            elif actual is None:
                missed += 1
            mistakes.append((name, field, show(expected), show(actual)))
    print(f"{name:12} {got_status:9} {want_status:9} " + " ".join(f"{m:>9}" for m in marks))

n = len(key)
print("\nAccuracy per field:")
for field in FIELDS:
    print(f"  {field:15} {correct[field]}/{n}  ({correct[field] / n:.0%})")
total_correct = sum(correct.values())
print(f"\nOverall fields: {total_correct}/{n * len(FIELDS)} ({total_correct / (n * len(FIELDS)):.0%})")
print(f"Status right (OK or FLAGGED as wanted): {status_right}/{n}")
print(f"Invented a value that should be empty: {invented}")
print(f"Left empty a value that existed:      {missed}")

if mistakes:
    print("\nEvery mistake:")
    for name, field, expected, actual in mistakes:
        print(f"  {name}  {field}: wanted {expected}  |  got {actual}")

with open("output/day14_report.json", "w") as f:
    json.dump({"files": n, "per_field": correct, "status_right": status_right, "mistakes": mistakes}, f, indent=2)
print("\nSaved to output/day14_results.json and output/day14_report.json")
