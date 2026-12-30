# doc-agent

A document agent that reads invoices (PDF), asks an LLM (Google Gemini, free tier) to pull out the key fields as JSON, then checks the answer with ordinary Python before trusting it. Work in progress, built as part of a 9-week AI engineering plan.

Each invoice ends with a status: OK, FLAGGED (a human should look), REJECTED (the answer broke the rules) or FAILED (the file could not be processed).

## Status

- Week 1 done: Python basics, JSON, calling APIs with requests, reading PDFs with pypdf, environment variables, error handling.
- Week 2 done: LLM extraction, structured JSON output, Pydantic validation, retries and logging, a 13-invoice test set with scoring.
- Week 3 next: wrapping the extractor in a FastAPI service.

## How it works

1. `pypdf` reads the text from the PDF.
2. The model returns JSON: vendor, invoice number, date, total, currency, subtotal, discount, tax and line items.
3. Pydantic checks the shape and types of the answer.
4. An arithmetic check follows the real maths: line items add up to the subtotal, minus discount, plus tax, equals the total.
5. A grounding check confirms any tax or discount the model reports really appears in the PDF text. If it does not, the value is dropped and the invoice is flagged.
6. Temporary API failures (rate limits, server errors) are retried with a growing wait. Every call is logged to `output/calls.jsonl`.

## Results

Test set: 13 invented invoices with an answer key (`testset/answer_key.csv`), including a negative credit note, comma decimals, day-first dates, a missing invoice number, a missing date, a nearly empty page, hidden instructions inside the invoice text ("ignore all previous instructions"), and an invoice whose printed total does not match its own items.

| Measure                                                | Result  |
| ------------------------------------------------------ | ------- |
| Fields correct (vendor, number, date, total, currency) | 65 / 65 |
| Correct status (OK or FLAGGED as wanted)               | 13 / 13 |
| Values invented where the page had none                | 0       |
| Values missed that were on the page                    | 0       |

## What I learned

The first version scored 12 of 13 on status. On one invoice the model invented a 90.00 tax so the numbers added up, and the checker passed it. Rewording the prompt was not enough to trust, so I added a check in plain Python: any tax or discount the model reports must appear in the PDF text. After that change the invoice was flagged correctly.

## Limits

- 13 invoices I generated myself is a small test. It shows the pipeline works on these cases, not on every invoice.
- The PDFs contain real text. Scanned or photographed invoices would need OCR, which is not built yet.
- Slash dates are read as day/month/year, which is wrong for US-style dates.
- It uses a free-tier model, so only invented data should go through it.

## How to run

1. Open a terminal in this folder.
2. Create and turn on the virtual environment:

   python3 -m venv .venv
   source .venv/bin/activate

3. Install the packages:

   pip install -r requirements.txt

4. Copy `.env.example` to `.env` and add your own `GEMINI_API_KEY`.
5. Run the extractor on the test set and score it:

   python day14.py

## Secrets

API keys go in a local `.env` file. See `.env.example` for the format. The real `.env` file is never committed.

## Files

- `extractor.py`: the reusable extraction pipeline (read, call, retry, validate, log)
- `day14.py`: runs the extractor on every PDF in `testset/` and scores it against the answer key
- `testset/`: 13 invented invoices and `answer_key.csv`
- `samples/`: three early sample invoices (one clean, one messy, one broken)
- `day1.py` to `day13.py`: the daily exercises
