from pydantic import BaseModel
from uuid import UUID

class MessageOut(BaseModel):
    id: UUID
    content: str

    class Config:
        orm_mode = True