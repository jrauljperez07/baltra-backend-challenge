from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from database.database_async import SessionLocal
from models.whatsapp_group import WhatsAppGroup
from schemas.whatsapp_group import WhatsAppGroupOut

router = APIRouter(prefix="/groups", tags=["Groups"])


async def get_db():
    async with SessionLocal() as session:
        yield session


@router.get("/", response_model=list[WhatsAppGroupOut])
async def list_whatsapp_groups(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(WhatsAppGroup).order_by(WhatsAppGroup.name.asc()))
    return result.scalars().all()
