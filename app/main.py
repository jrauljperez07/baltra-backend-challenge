from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from routers.health_router import router as health_router
from routers.messages import router as messages_router
from routers.groups import router as groups_router

from database.base import Base
from database.database_async import engine
from config.settings import settings

from models.message import Message
from models.scheduled_task import ScheduledTask
from models.whatsapp_group import WhatsAppGroup
from models.delivery_log import DeliveryLog

from database.database_sync import SessionSync
from database.seed import seed_whatsapp_groups

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=settings.APP_DESCRIPTION,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(messages_router)
app.include_router(groups_router)

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    with SessionSync() as session:
        seed_whatsapp_groups(session)
