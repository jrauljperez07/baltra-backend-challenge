from typing import TypedDict, List, Dict, Optional
from datetime import datetime


class MessageDeliveryState(TypedDict, total=False):
    tasks_to_send: List[Dict]
    send_results: List[Dict]
    updated_tasks: List[str]
    status: Optional[str]
