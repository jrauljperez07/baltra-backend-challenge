"""
UpdateTaskStatusNode updates the database status of each scheduled task after sending.
path: graphs/message_delivery/nodes/update_task_status.py
"""

import logging
from datetime import datetime
from typing import Dict, Callable
from sqlalchemy.orm import Session

from models.scheduled_task import ScheduledTask, TaskStatus

logger = logging.getLogger(__name__)


class UpdateTaskStatusNode:
    def __init__(self, db_session_factory: Callable[[], Session]):
        self.db_session_factory = db_session_factory

    def run(self, state: Dict) -> Dict:
        logger.info("[UpdateTaskStatusNode] Updating task statuses in the database...")

        send_results = state.get("send_results", [])
        updated = []

        if not send_results:
            logger.info("No send results to process.")
            return state

        with self.db_session_factory() as session:
            for result in send_results:
                task_id = result["task_id"]
                status_str = result["status"]
                error = result.get("error")

                try:
                    task = session.query(ScheduledTask).get(task_id)
                    if not task:
                        logger.warning(f"ScheduledTask not found: {task_id}")
                        continue

                    task.status = (
                        TaskStatus.sent if status_str == "sent" else TaskStatus.failed
                    )
                    task.sent_at = datetime.utcnow()
                    session.add(task)
                    updated.append(task_id)

                    logger.info(f"Task {task_id} marked as {task.status.value}")

                except Exception as e:
                    logger.exception(f"Failed to update task {task_id}: {e}")

            session.commit()

        state["updated_tasks"] = updated
        return state
