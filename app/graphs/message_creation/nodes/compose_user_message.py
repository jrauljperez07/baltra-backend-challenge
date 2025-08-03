"""
Compose a user-facing message based on the scheduling action and relevant details.
path: graphs/message_creation/nodes/compose_user_message.py
"""

import logging
from llm import get_llm
from langchain_core.prompts import PromptTemplate
from dateutil.parser import isoparse

logger = logging.getLogger(__name__)

class ComposeUserMessageNode:
    def __init__(self):
        self.llm = get_llm()
        self.prompt = PromptTemplate.from_template(
            """
            You are a helpful assistant in a scheduling system. A message has been scheduled to WhatsApp groups.
            Generate a clear, friendly confirmation message for the user using this data:

            - Message content: "{content}"
            - Target groups: {group_names}
            - Send time: {send_at}

            Write in second person. Make sure the user understands what's going to happen. Keep it short and useful.
            """
        )

    def run(self, state: dict) -> dict:

        if not state.get("should_schedule"):
            return state

        if not state.get("message") or not state.get("groups"):
            state["user_facing_message"] = "Could not compose summary: missing message or groups."
            state["status"] = "failed"
            return state

        group_names = ", ".join(state.get("groups", []))
        send_at = state.get("send_at")

        formatted_time = "unspecified time"
        if send_at:
            try:
                formatted_time = isoparse(send_at).strftime("%B %d at %I:%M %p")
            except Exception:
                formatted_time = str(send_at)

        prompt_input = {
            "content": state["message"],
            "group_names": group_names,
            "send_at": formatted_time,
        }

        try:
            prompt = self.prompt.format_prompt(**prompt_input)
            response = self.llm.invoke(prompt)
            state["user_facing_message"] = str(response.content).strip()
            state["status"] = "completed"
        except Exception:
            logger.exception("LLM failed to generate user-facing message.")
            state["user_facing_message"] = (
                "Message scheduling complete, but we couldn't generate a confirmation summary."
            )
            state["status"] = "partial_success"

        return state
