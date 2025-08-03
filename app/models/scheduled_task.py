"""
ScheduledTask model for the application.
path: models/scheduled_task.py
"""
from sqlalchemy import Column, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
import enum
from database.base import Base


class TaskStatus(str, enum.Enum):
    scheduled = "scheduled"
    sent = "sent"
    failed = "failed"
    canceled = "canceled"


class ScheduledTask(Base):
    __tablename__ = "scheduled_tasks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    send_at = Column(DateTime, nullable=False)
    status = Column(Enum(TaskStatus), default=TaskStatus.scheduled, nullable=False)

    message_id = Column(UUID(as_uuid=True), ForeignKey("messages.id"), nullable=False)
    group_id = Column(UUID(as_uuid=True), ForeignKey("whatsapp_groups.id"), nullable=False)

    message = relationship("Message", back_populates="tasks")
    group = relationship("WhatsAppGroup", back_populates="tasks")
