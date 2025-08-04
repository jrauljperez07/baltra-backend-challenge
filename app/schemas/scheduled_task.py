from pydantic import BaseModel
from datetime import datetime
from .message import MessageOut
from .whatsapp_group import WhatsAppGroupOut

class ScheduledTaskOut(BaseModel):
    id: str
    send_at: datetime
    status: str
    message: MessageOut
    group: WhatsAppGroupOut
