from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"service": "liveness-service", "status": "running"}


@app.post("/check")
def liveness_check(session_id: str):
    return {"session_id": session_id, "liveness_score": 0.95}