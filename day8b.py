import os
import requests
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-3.5-flash-lite"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

reader = PdfReader("samples/invoice_messy_01.pdf")
text = "\n".join((p.extract_text() or "") for p in reader.pages)

prompt = "Here is an invoice. Tell me the vendor, invoice number, date and total:\n\n" + text
body = {"contents": [{"parts": [{"text": prompt}]}]}
headers = {"x-goog-api-key": API_KEY, "Content-Type": "application/json"}

response = requests.post(URL, json=body, headers=headers, timeout=60)
response.raise_for_status()
print(response.json()["candidates"][0]["content"]["parts"][0]["text"])
