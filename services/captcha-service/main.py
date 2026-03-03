from fastapi import FastAPI
import random
import string

app = FastAPI()


@app.get("/health")
def health():
    return {"service": "captcha-service", "status": "running"}


@app.get("/generate")
def generate_captcha():
    captcha = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return {"captcha": captcha}