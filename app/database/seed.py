"""
Seed script for WhatsApp groups in the database.
Path: database/seed.py
"""
import uuid
from sqlalchemy.orm import Session
from models.whatsapp_group import WhatsAppGroup

def seed_whatsapp_groups(session: Session):
    predefined_groups = [
        {
            "id": uuid.UUID("a5e9d2fc-2d1d-4b3f-8a16-dc48d792ef18"),
            "whatsapp_id": "group-001",
            "name": "Marketing Team",
            "members_count": 10
        },
        {
            "id": uuid.UUID("b6c0de1a-3b5f-423e-b60b-511b8f3479ef"),
            "whatsapp_id": "group-002",
            "name": "Sales Team",
            "members_count": 8
        }
    ]

    existing = {g.id for g in session.query(WhatsAppGroup).all()}

    for group in predefined_groups:
        if group["id"] not in existing:
            session.add(WhatsAppGroup(**group))

    session.commit()
