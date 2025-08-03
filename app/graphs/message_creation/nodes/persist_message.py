"""
PersistMessageNode is responsible for persisting a message and optionally scheduling a task in the database.
path: graphs/message_creation/nodes/persist_message.py
"""

import logging
from sqlalchemy.orm import Session
from typing import Callable, List
from models.message import Message
from models.scheduled_task import ScheduledTask, TaskStatus

logger = logging.getLogger(__name__)

class PersistMessageNode:
    def __init__(self, db_session_factory: Callable[[], Session]):
        self.db_session_factory = db_session_factory

    def run(self, state: dict) -> dict:
        if not state.get("should_schedule", False):
            return state

        with self.db_session_factory() as session:
            message = Message(
                content=state["message"],
                generated_by_ai="ai" if state.get("was_generated") else "manual"
            )
            session.add(message)
            session.flush()
            state["message_id"] = str(message.id)

            scheduled_ids: List[str] = []
            for group_id in state.get("groups", []):
                task = ScheduledTask(
                    send_at=state["send_at"],
                    status=TaskStatus.scheduled,
                    message_id=message.id,
                    group_id=group_id
                )
                session.add(task)
                session.flush()
                scheduled_ids.append(str(task.id))

            state["scheduled_task_ids"] = scheduled_ids
            state["status"] = "completed"

            session.commit()

        return state
