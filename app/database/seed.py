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
            "name": "Marketing Team",
            "phone_number": "+1234567890"
        },
        {
            "id": uuid.UUID("b6c0de1a-3b5f-423e-b60b-511b8f3479ef"),
            "name": "Sales Team",
            "phone_number": "+0987654321"
        }
    ]

    existing = {g.id for g in session.query(WhatsAppGroup).all()}

    for group in predefined_groups:
        if group["id"] not in existing:
            session.add(WhatsAppGroup(**group))

    session.commit()
