from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"service": "face-service", "status": "running"}


@app.post("/match")
def face_match(session_id: str):
    return {"session_id": session_id, "face_match_score": 0.92}