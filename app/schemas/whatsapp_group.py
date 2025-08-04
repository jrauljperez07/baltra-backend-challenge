from pydantic import BaseModel
from uuid import UUID
from typing import Optional


class WhatsAppGroupOut(BaseModel):
    id: UUID
    name: str
    whatsapp_id: Optional[str] = None
    phone_number: Optional[str] = None

    class Config:
        orm_mode = True
