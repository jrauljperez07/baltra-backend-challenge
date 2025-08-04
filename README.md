# WhatsApp Campaign Backend 🚀

This backend powers the scheduling, generation, and delivery of WhatsApp messages using a programmable interface. It supports asynchronous message generation via LLMs, scheduling logic, delivery orchestration, and group/recipient management.

---

## Project Structure

```

.
├── app/
│   ├── main.py                # FastAPI entrypoint
│   ├── models/                # SQLAlchemy models
│   ├── schemas/               # Pydantic schemas
│   ├── routers/               # API routes
│   ├── tasks/                 # Celery tasks
│   ├── graphs/                # LangGraph workflows
│   ├── database/              # DB session + seed scripts
│   ├── config/                # Environment settings
│   └── utils/                 # Utility functions

````

---

## Environment Variables

Configure your environment via `.env` file:

```env
AWS_ACCESS_KEY_ID=sample-access-key
AWS_SECRET_ACCESS_KEY=sample-secret-key
AWS_REGION=us-west-2

BEDROCK_MODEL_ID=anthropic.claude-3-5-sonnet-20240620-v1:0

POSTGRES_USER=sampleuser
POSTGRES_PASSWORD=samplepassword
POSTGRES_DB=sampledb
POSTGRES_HOST=postgres
POSTGRES_PORT=5432

CELERY_BROKER_URL=redis://redis:6379/0
CELERY_BACKEND_URL=redis://redis:6379/0

WHATSAPP_ACCESS_TOKEN=sample-access-token
WHATSAPP_PHONE_NUMBER_ID=sample-phone-number-id
````

---

## Features

### 1. **Message Creation Flow**

* Users can submit a message *idea* and optionally trigger scheduling.
* If `should_schedule=false`, the system returns the AI-generated message and its parsed datetime.
* If `should_schedule=true`, the message is saved and scheduled for delivery.

**Workflow Location**:

```
graphs/message_creation/
```

### 2. **Scheduled Message Delivery**

A LangGraph runs every minute via Celery Beat to check for due messages and dispatch them.

**Graph logic**:

* `FetchScheduledTasksNode`: Loads due tasks.
* `SendWhatsAppMessageNode`: (Mock) sends to WhatsApp.
* `UpdateTaskStatusNode`: Marks each task as `sent` or `failed`.
* `LogMessageDeliveryNode`: Persists delivery logs.

**Graph Entry**: `tasks.message_delivery.run_message_delivery_graph`

---

## API Routes

### Messages

* `POST /messages/`
  Trigger message generation and optional scheduling.
  Payload: `MessageCreationRequest`
  Response: `MessageCreationResponse`

* `GET /messages/`
  Lists all scheduled messages with group and message details.

### Groups

* `GET /groups/`
  Lists all WhatsApp groups (can be single recipients or group chats).

---

## Database Models

### `Message`

* `id`: UUID
* `content`: Text
* `generated_by_ai`: Boolean
* `created_at`: Timestamp

### `ScheduledTask`

* `id`: UUID
* `send_at`: Timestamp
* `status`: Enum (`scheduled`, `sent`, `failed`)
* `message_id`: FK to `Message`
* `group_id`: FK to `WhatsAppGroup`

### `WhatsAppGroup`

* `id`: UUID
* `whatsapp_id`: (Optional) ID used for actual delivery
* `name`: Display name
* `phone_number`: Optional fallback for direct messaging

### `DeliveryLog`

* `id`: UUID
* `scheduled_task_id`: FK to `ScheduledTask`
* `status`: `sent` or `failed`
* `sent_at`: Timestamp
* `error_message`: Optional error

---

## ⏱ Celery & Beat

* `worker`: Handles async message delivery (graph execution).
* `beat`: Triggers the delivery graph every minute.

Startup command examples:

```bash
celery -A tasks.celery_app worker --loglevel=info
celery -A tasks.celery_app beat --loglevel=info
```

---

## Async vs Sync DB Usage

* **Async** sessions (`database_async.py`) are used for all HTTP endpoints.
* **Sync** sessions (`database_sync.py`) are used for LangGraph nodes and Celery tasks.

Use `SessionLocal` for async routes, and `SessionSync` for background jobs.

---

## Testing

You can test key endpoints using Swagger UI:

```
http://localhost:8000/docs
```

Or use tools like Postman with these JSON examples:

**Message Creation Example**:

```json
{
  "idea": "Promo for new product line",
  "group_id": "some-group-id",
  "should_schedule": false
}
```

---

## Future Improvements

* Replace `SendWhatsAppMessageNode` mock with real API call using WhatsApp Business API.
* Add authentication/authorization.
* Add message cancellation/rescheduling features.
* Add webhooks for delivery status tracking.

---

## Resources

* [FastAPI](https://fastapi.tiangolo.com/)
* [LangGraph](https://docs.langchain.com/langgraph/)
* [Celery](https://docs.celeryq.dev/)
* [SQLAlchemy](https://docs.sqlalchemy.org/)
* [PostgreSQL](https://www.postgresql.org/)
* [WhatsApp Business API](https://developers.facebook.com/docs/whatsapp)
