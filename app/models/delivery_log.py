# models/delivery_log.py
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from database.base import Base
import uuid

class DeliveryLog(Base):
    __tablename__ = "delivery_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    scheduled_task_id = Column(UUID(as_uuid=True), ForeignKey("scheduled_tasks.id"), nullable=False)
    status = Column(String, nullable=False)
    sent_at = Column(DateTime, nullable=False)
    error_message = Column(String, nullable=True)
