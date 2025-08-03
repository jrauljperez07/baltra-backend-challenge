"""
Generate a WhatsApp message and extract send_at from an idea.
path: graphs/message_creation/nodes/generate_message.py
"""
from graphs.message_creation.state import MessageCreationState
from llm import get_llm
from datetime import datetime
import re

class GenerateMessageNode:
    def __init__(self):
        self.llm = get_llm()

    def _build_prompt(self, idea: str) -> str:
        return (
            "You are an assistant that helps generate WhatsApp messages from user ideas.\n"
            "Return a short, clear message based on the idea, and extract the date/time when it should be sent.\n\n"
            f"Idea: {idea}\n\n"
            "Respond ONLY in the following JSON format:\n"
            "{\n"
            '  "message": "final WhatsApp message",\n'
            '  "send_at": "YYYY-MM-DDTHH:MM:SS"  // use ISO format or null if no date found\n'
            "}\n"
        )

    def run(self, state: MessageCreationState) -> MessageCreationState:
        if state.get("message") and state.get("send_at"):
            return state

        idea = state.get("idea")
        if not idea:
            raise ValueError("No idea provided for message generation.")

        prompt = self._build_prompt(idea)

        try:
            response = self.llm.invoke(prompt)
            raw = response.content.strip()

            import json
            parsed = json.loads(raw)

            message = parsed.get("message")
            send_at = parsed.get("send_at")

            if not message:
                raise ValueError("LLM did not return a valid 'message'.")

            state["message"] = message.strip()
            state["was_generated"] = True
            state["status"] = "message_generated"

            if send_at:
                try:
                    dt = datetime.fromisoformat(send_at)
                    state["send_at"] = dt.isoformat()
                except Exception:
                    state["send_at"] = None

            return state

        except Exception as e:
            raise RuntimeError(f"LLM failed to generate message and send_at: {e}")
