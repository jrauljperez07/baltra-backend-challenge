import logging
from langgraph.graph import StateGraph, END
from langchain_core.runnables import Runnable

from graphs.message_delivery.state import MessageDeliveryState
from graphs.message_delivery.nodes.fetch_scheduled_tasks import FetchScheduledTasksNode
from graphs.message_delivery.nodes.send_whatsapp_message import SendWhatsAppMessageNode
from graphs.message_delivery.nodes.update_task_status import UpdateTaskStatusNode
from graphs.message_delivery.nodes.log_message_delivery import LogMessageDeliveryNode

from database.database_sync import SessionSync

logger = logging.getLogger("message_delivery_graph")


def build_message_delivery_graph() -> Runnable:
    logger.info("[MessageDeliveryGraph] Building LangGraph...")

    builder = StateGraph(MessageDeliveryState)

    fetch_tasks_node = FetchScheduledTasksNode(db_session_factory=SessionSync)
    update_node = UpdateTaskStatusNode(db_session_factory=SessionSync)
    log_node = LogMessageDeliveryNode(db_session_factory=SessionSync)

    send_node = SendWhatsAppMessageNode()

    builder.add_node("fetch_tasks", fetch_tasks_node.run)
    builder.add_node("send_messages", send_node.run)
    builder.add_node("update_status", update_node.run)
    builder.add_node("log_delivery", log_node.run)

    builder.set_entry_point("fetch_tasks")
    builder.add_edge("fetch_tasks", "send_messages")
    builder.add_edge("send_messages", "update_status")
    builder.add_edge("update_status", "log_delivery")
    builder.add_edge("log_delivery", END)

    logger.info("[MessageDeliveryGraph] Graph compiled successfully.")
    return builder.compile()
