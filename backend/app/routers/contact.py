from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db import get_db
from app.schemas.contact_message import (
    ContactMessageCreate,
    ContactMessageResponse,
)
from app.services.contact_service import (
    create_contact_message,
    get_contact_messages,
)

router = APIRouter(prefix="/contact", tags=["Contact"])


@router.post(
    "/",
    response_model=ContactMessageResponse,
    status_code=status.HTTP_201_CREATED,
)
def send_contact_message(
    message_in: ContactMessageCreate,
    db: Session = Depends(get_db),
):
    return create_contact_message(db, message_in=message_in)


@router.get("/", response_model=list[ContactMessageResponse])
def list_contact_messages(
    db: Session = Depends(get_db),
):
    return get_contact_messages(db)