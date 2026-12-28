import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print("Missing GEMINI_API_KEY. Add it to your .env file.")
    raise SystemExit(1)

# change this if AI Studio shows a different free model
MODEL = "gemini-3.5-flash-lite"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"


def ask(prompt):
    body = {"contents": [{"parts": [{"text": prompt}]}]}
    headers = {"x-goog-api-key": API_KEY, "Content-Type": "application/json"}
    response = requests.post(URL, json=body, headers=headers, timeout=60)
    response.raise_for_status()
    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]


try:
    print(ask("In one sentence, what is an invoice?"))
except requests.exceptions.HTTPError as e:
    print("The API returned an error:", e.response.status_code)
    print(e.response.text[:300])
except Exception as e:
    print("The call failed:", type(e).__name__, e)
