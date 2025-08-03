"""
Schemas for WhatsApp message creation.
path: schemas/message_creation.py
"""
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field

class MessageCreationRequest(BaseModel):
    idea: Optional[str] = Field(None, description="Base text from which to automatically generate the message.")
    message: Optional[str] = Field(None, description="Final message that will be sent to WhatsApp.")
    send_at: Optional[datetime] = Field(None, description="Date and time when the message will be sent (ISO 8601 format).")
    groups: Optional[List[str]] = Field(default=None, description="List of WhatsApp group UUIDs that will receive the message.")
    should_schedule: bool = Field(..., description="Indicates whether the message should be scheduled or just generated.")


class MessageCreationResponse(BaseModel):
    idea: Optional[str] = Field(None, description="Base text from which the message was generated, if applicable.")
    message: Optional[str] = Field(None, description="Generated or sent message via WhatsApp.")
    send_at: Optional[datetime] = Field(None, description="Scheduled date and time for sending the message.")
    groups: Optional[List[str]] = Field(default=None, description="List of UUIDs of the recipient groups for the message.")
    message_id: Optional[str] = Field(None, description="UUID of the message persisted in the database.")
    scheduled_task_ids: Optional[List[str]] = Field(default=None, description="List of UUIDs for scheduled tasks in the database.")
    user_facing_message: Optional[str] = Field(None, description="Message generated to confirm to the user what happened.")
    status: str = Field(..., description="Final status of the operation: completed, failed, partial_success, etc.")
