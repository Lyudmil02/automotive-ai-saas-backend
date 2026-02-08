from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, JSON, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class AutomotiveReport(Base):
    __tablename__ = "automotive_reports"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    description = Column(String, nullable=False)
    obd_codes = Column(JSON, nullable=True)

    analysis = Column(String, nullable=False)
    severity = Column(String, nullable=False)  # low | medium | high
    can_drive = Column(Boolean, nullable=False)

    recommendations = Column(JSON, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", backref="automotive_reports")
