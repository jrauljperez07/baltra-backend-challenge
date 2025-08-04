"""
LogMessageDeliveryNode stores a record of each delivery attempt in a DeliveryLog table.
path: graphs/message_delivery/nodes/log_message_delivery.py
"""

import logging
from typing import Dict, Callable
from datetime import datetime
from sqlalchemy.orm import Session

from models.delivery_log import DeliveryLog

logger = logging.getLogger(__name__)


class LogMessageDeliveryNode:
    def __init__(self, db_session_factory: Callable[[], Session]):
        self.db_session_factory = db_session_factory

    def run(self, state: Dict) -> Dict:
        send_results = state.get("send_results", [])

        if not send_results:
            return state

        with self.db_session_factory() as session:
            for result in send_results:
                try:
                    log_entry = DeliveryLog(
                        scheduled_task_id=result["task_id"],
                        status=result["status"],
                        sent_at=datetime.utcnow(),
                        error_message=result.get("error")
                    )
                    session.add(log_entry)
                    logger.info(f"Logged delivery for task {result['task_id']}")
                except Exception as e:
                    logger.exception(f"Failed to log delivery for task {result['task_id']}: {e}")

            session.commit()

        return state
