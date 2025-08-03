"""
Graph definition for WhatsApp message creation.
path: graphs/message_creation/graph.py
"""
import logging
from langgraph.graph import StateGraph, END
from langchain_core.runnables import Runnable

from graphs.message_creation.state import MessageCreationState
from graphs.message_creation.nodes.validate_input import ValidateInputNode
from graphs.message_creation.nodes.generate_message import GenerateMessageNode
from graphs.message_creation.nodes.persist_message import PersistMessageNode
from graphs.message_creation.nodes.compose_user_message import ComposeUserMessageNode

from database.database_sync import SessionSync

logger = logging.getLogger("message_creation_graph")


def build_message_creation_graph() -> Runnable:
    logger.info("[MessageCreationGraph] Building LangGraph...")

    builder = StateGraph(MessageCreationState)
    
    validate_input_node = ValidateInputNode()
    generate_message_node = GenerateMessageNode()
    persist_message_node = PersistMessageNode(db_session_factory=SessionSync)
    compose_user_message_node = ComposeUserMessageNode()

    builder.add_node("validate_input", validate_input_node.run)
    builder.add_node("generate_message", generate_message_node.run)
    builder.add_node("persist_message", persist_message_node.run)
    builder.add_node("compose_user_message", compose_user_message_node.run)

    builder.set_entry_point("validate_input")
    builder.add_edge("validate_input", "generate_message")
    builder.add_edge("generate_message", "persist_message")
    builder.add_edge("persist_message", "compose_user_message")
    builder.add_edge("compose_user_message", END)

    logger.info("[MessageCreationGraph] Graph compiled successfully.")
    return builder.compile()
