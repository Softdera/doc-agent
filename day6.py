import json
import re
from pathlib import Path

from pypdf import PdfReader


def read_pdf(path):
    reader = PdfReader(path)
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def find(pattern, text):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else None


def to_number(value):
    if value is None:
        return None
    value = value.strip().rstrip(".,")
    if "," in value and "." not in value:
        value = value.replace(",", ".")
    else:
        value = value.replace(",", "")
    try:
        return float(value)
    except ValueError:
        return None


def extract_fields(text):
    return {
        "invoice_number": find(r"(?:invoice number:|inv no)\s*([A-Z0-9-]+)", text),
        "date_raw": find(r"(?:invoice date:|date)\s*(\d{4}-\d{2}-\d{2}|\d{2}/\d{2}/\d{4})", text),
        "total": to_number(find(r"\btotal[^\d]*([\d][\d.,]*)", text)),
        "currency": find(r"\b(USD|EUR|GBP|NGN)\b", text),
    }


def process_file(path):
    try:
        text = read_pdf(path)
    except Exception as e:
        return {"file": path.name, "ok": False, "error": type(e).__name__}
    fields = extract_fields(text)
    missing = [k for k, v in fields.items() if v is None]
    return {"file": path.name, "ok": True, "fields": fields, "missing": missing}


def main():
    files = sorted(Path("samples").glob("*.pdf"))
    if not files:
        print("No PDFs found in the samples folder.")
        return
    results = [process_file(p) for p in files]

    Path("output").mkdir(exist_ok=True)
    with open("output/results.json", "w") as f:
        json.dump(results, f, indent=2)

    for r in results:
        if r["ok"]:
            print(r["file"], "->", r["fields"], "missing:", r["missing"])
        else:
            print(r["file"], "-> FAILED:", r["error"])
    print("Saved output/results.json")


main()
