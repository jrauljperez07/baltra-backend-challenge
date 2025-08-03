from typing import TypedDict, Optional, List
from datetime import datetime

class MessageCreationState(TypedDict, total=False):
    idea: Optional[str]
    message: Optional[str]
    send_at: Optional[str]
    should_schedule: Optional[bool]
    groups: Optional[List[str]]
    generated_by_ai: Optional[bool]

    message_id: Optional[str]
    scheduled_task_ids: Optional[List[str]]
    user_facing_message: Optional[str]
    status: Optional[str]
