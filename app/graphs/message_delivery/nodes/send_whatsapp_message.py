import logging
import requests
from typing import Dict, List
from config.settings import settings

logger = logging.getLogger(__name__)

class SendWhatsAppMessageNode:
    def run(self, state: Dict) -> Dict:
        tasks: List[Dict] = state.get("tasks_to_send", [])
        results = []

        if not tasks:
            logger.info("No tasks to send.")
            state["send_results"] = []
            return state

        for idx, task in enumerate(tasks, 1):
            task_id = task.get("task_id")
            message = task.get("message")
            group_info = task.get("group", {})
            phone_number = group_info.get("phone_number")
            group_id = group_info.get("id")
            group_name = group_info.get("name")

            if not phone_number:
                logger.warning(f"Task {task_id} (Group: {group_name} - {group_id}) has no phone_number.")
                results.append({
                    "task_id": task_id,
                    "status": "failed",
                    "error": "Missing phone number in group."
                })
                continue

            try:
                url = f"https://graph.facebook.com/v19.0/{settings.WHATSAPP_PHONE_NUMBER_ID}/messages"
                headers = {
                    "Authorization": f"Bearer {settings.WHATSAPP_ACCESS_TOKEN}",
                    "Content-Type": "application/json"
                }

                payload = {
                    "messaging_product": "whatsapp",
                    "to": phone_number,
                    "type": "text",
                    "text": {
                        "preview_url": False,
                        "body": message
                    }
                }

                logger.debug(f"Sending payload for task {task_id} to {phone_number}: {payload}")

                response = requests.post(url, headers=headers, json=payload)
                response.raise_for_status()

                results.append({
                    "task_id": task_id,
                    "status": "sent"
                })

            except requests.exceptions.RequestException as e:
                logger.warning(f"Failed to send message to {phone_number} [task {task_id}]: {e}")
                results.append({
                    "task_id": task_id,
                    "status": "failed",
                    "error": str(e)
                })

        logger.info(f"[SendWhatsAppMessageNode] Completed. Sent: {len([r for r in results if r['status'] == 'sent'])}, Failed: {len([r for r in results if r['status'] == 'failed'])}")

        state["send_results"] = results
        return state
