from sqlalchemy import Column, String, Float, Integer;
from sqlalchemy.dialects.postgresql import UUID;
from sqlalchemy.orm import declarative_base;
import uuid;

Base = declarative_base()

class Product(Base):
    __tablename__ = "products";
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4);
    name = Column(String(255), nullable=False, index=True);
    description = Column(String(500), nullable=True);
    price = Column(Float, nullable=False);
    quantity = Column(Integer, nullable=False, default=0);