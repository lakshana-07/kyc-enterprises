from fastapi import FastAPI
import redis
import random

app = FastAPI()
redis_client = redis.Redis(host="redis", port=6379, decode_responses=True)


@app.get("/health")
def health():
    return {"service": "otp-service", "status": "running"}


@app.post("/send")
def send_otp(phone_number: str):
    otp = str(random.randint(100000, 999999))
    redis_client.setex(f"otp:{phone_number}", 300, otp)
    return {"message": "OTP generated", "otp": otp}


@app.post("/verify")
def verify_otp(phone_number: str, otp: str):
    stored = redis_client.get(f"otp:{phone_number}")
    if stored == otp:
        return {"status": "verified"}
    return {"status": "invalid"}