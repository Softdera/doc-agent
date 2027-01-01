from fastapi import FastAPI

app = FastAPI(title="doc-agent")


@app.get("/")
def home():
    return {"message": "doc-agent is running"}


@app.get("/health")
def health():
    return {"status": "ok"}
