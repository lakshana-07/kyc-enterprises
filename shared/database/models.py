from sqlalchemy import Column, String, Boolean, DateTime, Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from .base import Base


class Session(Base):
    __tablename__ = "sessions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    phone_number = Column(String, nullable=False)

    otp_verified = Column(Boolean, default=False)
    document_verified = Column(Boolean, default=False)
    face_verified = Column(Boolean, default=False)
    liveness_verified = Column(Boolean, default=False)
    voice_verified = Column(Boolean, default=False)
    captcha_verified = Column(Boolean, default=False)

    final_score = Column(Float, default=0.0)
    status = Column(String, default="pending")

    created_at = Column(DateTime(timezone=True), server_default=func.now())