from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"service": "document-service", "status": "running"}


@app.post("/verify")
def verify_document(document_id: str):
    return {"document_id": document_id, "verified": True}