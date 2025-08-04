from pydantic import BaseModel
from datetime import datetime
from .message import MessageOut
from .whatsapp_group import WhatsAppGroupOut
from uuid import UUID

class ScheduledTaskOut(BaseModel):
    id: UUID
    send_at: datetime
    status: str
    message: MessageOut
    group: WhatsAppGroupOut

    class Config:
        orm_mode = True