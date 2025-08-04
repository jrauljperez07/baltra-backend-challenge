"""
Message delivery task for the Celery application.
Path: tasks/message_delivery.py
"""

from celery_app import celery_app
from graphs.message_delivery.graph import build_message_delivery_graph
import logging

logger = logging.getLogger(__name__)

@celery_app.task(name="tasks.message_delivery.run_message_delivery_graph")
def run_message_delivery_graph():
    graph = build_message_delivery_graph()
    result = graph.invoke({})
    return result
