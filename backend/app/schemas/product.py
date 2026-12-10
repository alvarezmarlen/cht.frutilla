from datetime import datetime
from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    description: str | None = None
    price: float = Field(..., gt=0)
    category: str | None = Field(default=None, max_length=80)
    image_url: str | None = None
    is_available: bool = True


class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = None
    price: float | None = Field(default=None, gt=0)
    category: str | None = Field(default=None, max_length=80)
    image_url: str | None = None
    is_available: bool | None = None

class ProductResponse(ProductBase):
    id: int
    created_at: datetime

    model_config = {"from_attributes": True}