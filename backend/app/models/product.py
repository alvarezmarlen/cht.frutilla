from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Integer, String, Numeric
from app.db import Base



class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(String)
    price = Column(Numeric(10, 2), nullable=False)
    image_url = Column(String)
    category = Column(String, nullable=False)
    is_available = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False,                
    )
