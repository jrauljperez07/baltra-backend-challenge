"""
FetchScheduledTasksNode retrieves all scheduled tasks due for delivery.
path: graphs/message_delivery/nodes/fetch_scheduled_tasks.py
"""

from datetime import datetime, timezone
from typing import List
from sqlalchemy.orm import Session
from models.scheduled_task import ScheduledTask, TaskStatus
from models.message import Message

import logging

logger = logging.getLogger(__name__)

class FetchScheduledTasksNode:
    def __init__(self, db_session_factory):
        self.db_session_factory = db_session_factory

    def run(self, state: dict) -> dict:
        now = datetime.now(timezone.utc)

        with self.db_session_factory() as session:
            tasks: List[ScheduledTask] = (
                session.query(ScheduledTask)
                .filter(
                    ScheduledTask.status == TaskStatus.scheduled,
                    ScheduledTask.send_at <= now
                )
                .join(Message)
                .all()
            )

            if not tasks:
                logger.info("No scheduled tasks found for delivery.")
                state["tasks_to_send"] = []
                return state

            result = []
            for task in tasks:
                result.append({
                    "task_id": str(task.id),
                    "message_id": str(task.message_id),
                    "group_id": str(task.group_id),
                    "send_at": task.send_at.isoformat(),
                    "message": task.message.content,
                })

            logger.info(f"Found {len(result)} scheduled task(s) ready to be sent.")
            state["tasks_to_send"] = result

        return state
