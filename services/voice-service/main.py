from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"service": "voice-service", "status": "running"}


@app.post("/verify")
def verify_voice(session_id: str):
    return {"session_id": session_id, "voice_match_score": 0.88}