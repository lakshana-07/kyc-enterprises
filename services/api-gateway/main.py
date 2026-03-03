from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
import httpx
import redis
import time
import os
from jose import jwt

app = FastAPI()

# ENV (move to .env later)
SECRET_KEY = "supersecretkey"
ALGORITHM = "HS256"
RATE_LIMIT = 10  # requests per minute

redis_client = redis.Redis(host="redis", port=6379, decode_responses=True)

# -------------------------
# JWT Issue
# -------------------------
@app.post("/auth/token")
async def generate_token(user_id: str):
    payload = {
        "user_id": user_id,
        "exp": int(time.time()) + 3600
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token}

# -------------------------
# Rate Limiting Middleware
# -------------------------
@app.middleware("http")
async def rate_limit(request: Request, call_next):
    client_ip = request.client.host
    key = f"rate:{client_ip}"

    current = redis_client.get(key)

    if current and int(current) >= RATE_LIMIT:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    pipe = redis_client.pipeline()
    pipe.incr(key, 1)
    pipe.expire(key, 60)
    pipe.execute()

    response = await call_next(request)
    return response

# -------------------------
# Proxy to Session Service
# -------------------------
@app.post("/session/create")
async def proxy_session(request: Request):
    data = await request.json()

    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://session-service:8000/create-session",
            params=data
        )

    return JSONResponse(content=response.json())