from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class ContactMessageBase(BaseModel):
    client_name: str = Field(..., min_length=1, max_length=120)
    client_email: EmailStr
    message: str = Field(..., min_length=1)
    
class ContactMessageCreate(ContactMessageBase):
    pass


class ContactMessageResponse(ContactMessageBase):
    id: int
    created_at: datetime

    model_config = {"from_attributes": True}

