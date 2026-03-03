from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"service": "scoring-service", "status": "running"}


@app.post("/calculate")
def calculate_score(
    face_score: float,
    liveness_score: float,
    voice_score: float
):
    final_score = (
        face_score * 0.4 +
        liveness_score * 0.4 +
        voice_score * 0.2
    )
    return {"final_score": round(final_score, 2)}