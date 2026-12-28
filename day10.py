import json
import datetime as dt
from pathlib import Path
from typing import Optional

from pydantic import BaseModel, ConfigDict, ValidationError, field_validator


class LineItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    description: Optional[str] = None
    quantity: Optional[float] = None
    unit_price: Optional[float] = None
    amount: Optional[float] = None


class Invoice(BaseModel):
    model_config = ConfigDict(extra="forbid")

    vendor: Optional[str] = None
    invoice_number: Optional[str] = None
    date: Optional[dt.date] = None
    total: Optional[float] = None
    currency: Optional[str] = None
    line_items: list[LineItem] = []

    @field_validator("currency")
    @classmethod
    def currency_is_3_letters(cls, value):
        if value is None:
            return value
        if len(value) != 3 or not value.isalpha():
            raise ValueError("currency must be a 3-letter code such as USD")
        return value.upper()


def check_totals(invoice):
    """Plain Python check, no AI: do the line items add up to the total?"""
    warnings = []
    amounts = [
        item.amount for item in invoice.line_items if item.amount is not None]
    if invoice.total is None:
        warnings.append("total is missing")
    elif amounts and abs(sum(amounts) - invoice.total) > 0.01:
        warnings.append(
            f"line items add up to {sum(amounts):.2f} but total is {invoice.total:.2f}")
    return warnings


def validate(data):
    try:
        invoice = Invoice(**data)
    except ValidationError as e:
        problems = [
            f"{'.'.join(str(p) for p in err['loc'])}: {err['msg']}" for err in e.errors()]
        return {"status": "REJECTED", "problems": problems}
    warnings = check_totals(invoice)
    return {"status": "FLAGGED" if warnings else "OK", "problems": warnings}


# Part 1: validate the real results saved by day9.py
print("=== Real results from day9 ===")
path = Path("output/day9_results.json")
if not path.exists():
    print("Run day9.py first.")
else:
    for r in json.loads(path.read_text()):
        if not r["ok"]:
            print(r["file"], "-> skipped (extraction failed):", r["error"])
            continue
        result = validate(r["data"])
        print(r["file"], "->", result["status"], result["problems"])

# Part 2: made-up bad answers, to prove the checks catch them
print()
print("=== Made-up bad answers ===")
bad_answers = {
    "total is text": {"vendor": "A Ltd", "total": "about 500", "currency": "USD"},
    "bad date": {"vendor": "A Ltd", "date": "last Tuesday", "total": 10.0, "currency": "USD"},
    "bad currency": {"vendor": "A Ltd", "total": 10.0, "currency": "dollars"},
    "extra key": {"vendor": "A Ltd", "total": 10.0, "currency": "USD", "mood": "happy"},
    "total does not add up": {
        "vendor": "A Ltd",
        "total": 999.0,
        "currency": "USD",
        "line_items": [{"description": "x", "amount": 100.0}, {"description": "y", "amount": 50.0}],
    },
}
for name, data in bad_answers.items():
    result = validate(data)
    print(name, "->", result["status"], result["problems"])
