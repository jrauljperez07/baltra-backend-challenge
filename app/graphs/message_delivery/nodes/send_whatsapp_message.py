"""
SendWhatsAppMessageNode simulates sending messages to WhatsApp groups.
path: graphs/message_delivery/nodes/send_whatsapp_message.py
"""

import logging
from time import sleep
from random import random
from typing import Dict, List

logger = logging.getLogger(__name__)


class SendWhatsAppMessageNode:
    def run(self, state: Dict) -> Dict:
        tasks: List[Dict] = state.get("tasks_to_send", [])
        results = []

        if not tasks:
            logger.info("No tasks to send.")
            state["send_results"] = []
            return state

        for task in tasks:
            task_id = task["task_id"]
            group_id = task["group_id"]
            message = task["message"]

            try:
                logger.info(f"Mock sending to group {group_id}: {message}")
                sleep(0.2)

                if random() < 0.1:
                    raise Exception("Simulated WhatsApp API error")

                results.append({
                    "task_id": task_id,
                    "status": "sent"
                })
                logger.info(f"Message sent successfully to group {group_id} [task {task_id}]")

            except Exception as e:
                logger.warning(f"Failed to send message to group {group_id} [task {task_id}]: {e}")
                results.append({
                    "task_id": task_id,
                    "status": "failed",
                    "error": str(e)
                })

        state["send_results"] = results
        return state
