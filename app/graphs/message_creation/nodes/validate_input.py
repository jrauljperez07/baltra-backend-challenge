"""
ValidateInputNode is responsible for validating the input data for message creation.
path: graphs/message_creation/nodes/validate_input.py
"""

from typing import Union
from datetime import datetime
from graphs.message_creation.state import MessageCreationState


class ValidateInputNode:
    def run(self, state: MessageCreationState) -> MessageCreationState:
        idea = state.get("idea")
        message = state.get("message")
        groups = state.get("groups")
        send_at = state.get("send_at")
        should_schedule = state.get("should_schedule")

        if should_schedule not in [True, False]:
            raise ValueError("Missing or invalid 'should_schedule' flag. Must be true or false.")

        if should_schedule is False:
            if not idea:
                raise ValueError("When should_schedule is false, 'idea' is required.")

        if should_schedule is True:
            if not message:
                raise ValueError("When should_schedule is true, 'message' is required.")
            if not send_at:
                raise ValueError("When should_schedule is true, 'send_at' is required.")
            if not groups or not isinstance(groups, list) or not all(isinstance(g, str) for g in groups):
                raise ValueError("When should_schedule is true, you must provide a valid list of WhatsApp group identifiers.")

        if send_at:
            if isinstance(send_at, datetime):
                send_at_str = send_at.isoformat()
            elif isinstance(send_at, str):
                try:
                    datetime.fromisoformat(send_at)
                    send_at_str = send_at
                except ValueError:
                    raise ValueError("Invalid 'send_at' format. It must be ISO 8601 (e.g., '2025-08-03T14:30:00').")
            else:
                raise ValueError("'send_at' must be a string or datetime object.")

            state["send_at"] = send_at_str

        return state
