from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import uuid

from shared.database.base import Base
from shared.database.models import Session

DATABASE_URL = "postgresql://kycuser:kycpass@postgres:5432/kycdb"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def health():
    return {"service": "session-service", "status": "running"}


@app.post("/create-session")
def create_session(phone_number: str):
    db = SessionLocal()

    new_session = Session(
        phone_number=phone_number
    )

    db.add(new_session)
    db.commit()
    db.refresh(new_session)

    return {"session_id": str(new_session.id)}