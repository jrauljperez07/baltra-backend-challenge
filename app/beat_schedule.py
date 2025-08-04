from celery.schedules import crontab

beat_schedule = {
    "run-message-delivery-graph-every-minute": {
        "task": "tasks.message_delivery.run_message_delivery_graph",
        "schedule": crontab(),
    },
}
