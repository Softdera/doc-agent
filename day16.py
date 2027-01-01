import tempfile
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile

from extractor import extract_file

app = FastAPI(title="doc-agent")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/extract")
async def extract(file: UploadFile = File(...)):
    # Keep only the file's own name, never a path someone typed in
    name = Path(file.filename or "").name

    if not name.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400, detail="Only PDF files are accepted")

    content = await file.read()
    if len(content) == 0:
        raise HTTPException(status_code=400, detail="The file is empty")

    # Save the upload in a temporary folder, run the extractor, then delete it
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / name
        path.write_bytes(content)
        result = extract_file(str(path))

    result["file"] = name
    return result
