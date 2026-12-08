from sqlalchemy.orm import Session
from app.models.contact_message import ContactMessage
from app.schemas.contact_message import ContactMessageCreate


def create_contact_message(
    db: Session, message_in: ContactMessageCreate
) -> ContactMessage:
    contact_message = ContactMessage(**message_in.model_dump())
    db.add(contact_message)
    db.commit()
    db.refresh(contact_message)
    return contact_message


def get_contact_messages(db: Session) -> list[ContactMessage]:
    return db.query(ContactMessage).order_by(ContactMessage.created_at.desc()).all()