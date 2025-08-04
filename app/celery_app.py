"""
Celery application setup for the worker and beat.
path: celery_app.py
"""
import logging
from config.settings import settings
from beat_schedule import beat_schedule
from celery import Celery

logging.basicConfig(level=logging.INFO)

celery_app = Celery(
    "worker",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_BACKEND_URL,
    include=["tasks.message_delivery"],
)

celery_app.conf.update(
    task_track_started=True,
    task_time_limit=300,
    timezone="UTC",
    beat_schedule=beat_schedule,
)
