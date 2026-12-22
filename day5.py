import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("MY_API_KEY")

if not key:
    print("MY_API_KEY is missing. Add it to your .env file.")
    raise SystemExit(1)

print("Key loaded:", key[:4] + "..." + key[-2:])
