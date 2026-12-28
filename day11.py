import json
from pathlib import Path

from extractor import LOG_FILE, extract_file

files = sorted(Path("samples").glob("*.pdf"))
results = [extract_file(p) for p in files]

Path("output").mkdir(exist_ok=True)
with open("output/day11_results.json", "w") as f:
    json.dump(results, f, indent=2)

for r in results:
    print(f"{r['file']:24} {r['status']:9} {r['seconds']:>6}s  {r['problems']}")

print()
print("Call log:", LOG_FILE)
