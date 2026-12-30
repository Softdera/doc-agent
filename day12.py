import json
import time
from pathlib import Path

from extractor import extract_file

Path("output").mkdir(exist_ok=True)

results = []
for pdf in sorted(Path("testset").glob("*.pdf")):
    result = extract_file(str(pdf))
    results.append(result)
    print(f"{pdf.name:12} {result['status']:9} {result['seconds']:.2f}s")
    time.sleep(4)

with open("output/day12_results.json", "w") as f:
    json.dump(results, f, indent=2, default=str)

ok = sum(1 for r in results if r["status"] == "OK")
print(f"\n{ok} of {len(results)} came back OK")
print("Saved to output/day12_results.json")
