from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Integer, String, Text
from app.db import Base


class ContactMessage(Base):
    __tablename__ = "contact_messages"

    id = Column(Integer, primary_key=True)
    client_name = Column(String, nullable=False)
    client_email = Column(String, nullable=False)
    message = Column(Text, nullable=False)
    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )