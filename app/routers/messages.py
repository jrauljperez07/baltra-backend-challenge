from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from database.database_async import SessionLocal
from graphs.message_creation.graph import build_message_creation_graph
from schemas.message_creation import MessageCreationRequest, MessageCreationResponse
from schemas.scheduled_task import ScheduledTaskOut
from models.scheduled_task import ScheduledTask

router = APIRouter(prefix="/messages", tags=["Messages"])


async def get_db():
    async with SessionLocal() as session:
        yield session


@router.post("/", response_model=MessageCreationResponse)
def create_message(payload: MessageCreationRequest):
    try:
        graph = build_message_creation_graph()
        result = graph.invoke(payload.dict())
        return MessageCreationResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/", response_model=list[ScheduledTaskOut])
async def list_scheduled_messages(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(ScheduledTask)
        .options(
            selectinload(ScheduledTask.message),
            selectinload(ScheduledTask.group)
        )
        .order_by(ScheduledTask.send_at.desc())
    )
    return result.scalars().all()
