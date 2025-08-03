"""
Message model for the application.
path: models/message.py
"""

from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from database.base import Base

class Message(Base):
    __tablename__ = "messages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    content = Column(Text, nullable=False)
    generated_by_ai = Column(String, default="manual")
    created_at = Column(DateTime, server_default="now()")

    tasks = relationship("ScheduledTask", back_populates="message", cascade="all, delete")
