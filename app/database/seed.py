import uuid
from sqlalchemy.orm import Session
from models.whatsapp_group import WhatsAppGroup
from config.settings import settings

def seed_whatsapp_groups(session: Session):
    predefined_groups = [
        {
            "id": uuid.UUID("c7d1e2b3-4f6a-4c8b-9d0e-1f2a3b4c5d6e"),
            "name": "Jesus Raul Jimenez Perez",
            "phone_number": "528121945288",
        }
    ]

    existing = {g.id for g in session.query(WhatsAppGroup).all()}

    for group in predefined_groups:
        if group["id"] not in existing:
            session.add(WhatsAppGroup(**group))

    session.commit()
