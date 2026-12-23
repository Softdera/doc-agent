# doc-agent

A document agent that reads invoices (PDF), extracts key fields such as invoice number, date and total, and saves the results as JSON. Work in progress, built as part of a 9-week AI engineering plan.

## Status

- Week 1 done: Python basics, JSON, calling APIs with requests, reading PDFs with pypdf, environment variables, error handling.
- Week 2 next: extracting fields from messy invoices with an AI model, and checking the answers with code.

## How to run

1. Open a terminal in this folder.
2. Create and turn on the virtual environment:
   python3 -m venv .venv
   source .venv/bin/activate
3. Install the packages:
   pip install -r requirements.txt
4. Run the Week 1 review script:
   python day6.py

It reads the PDFs in the samples folder and writes the results to output/results.json. The file broken.pdf is a deliberate fake used to test error handling.

## Secrets

API keys go in a local .env file. See .env.example for the format. The real .env file is never committed.

## Files

- day1.py to day6.py: the daily exercises
- samples/: sample invoices (one clean, one messy, one broken)
- day6.py: the Week 1 mini review, which combines reading PDFs, extracting fields, saving JSON and handling errors
