# app/models/refresh_token.py
from datetime import datetime, timedelta
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)

    token = Column(String, unique=True, index=True, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    last_used_at = Column(DateTime, nullable=True)

    expires_at = Column(DateTime, nullable=False)
    revoked = Column(Boolean, default=False)

    rotated_from = Column(Integer, ForeignKey("refresh_tokens.id"), nullable=True)

    user = relationship("User", backref="refresh_tokens")
