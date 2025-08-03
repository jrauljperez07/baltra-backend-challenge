"""
WhatsAppGroup model for the application.
path: models/whatsapp_group.py
"""
from sqlalchemy import Column, String, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from database.base import Base

class WhatsAppGroup(Base):
    __tablename__ = "whatsapp_groups"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    whatsapp_id = Column(String, nullable=False, unique=True)
    name = Column(String, nullable=False)
    members_count = Column(Integer, nullable=True)

    tasks = relationship("ScheduledTask", back_populates="group")
