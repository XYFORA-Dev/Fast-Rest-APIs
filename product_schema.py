from pydantic import BaseModel, Field;
from typing import Optional;
from uuid import UUID;

class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255);
    description: Optional[str] = Field(None, max_length=500);
    price: float = Field(..., gt=0);
    quantity: int = Field(..., ge=0);

class ProductCreate(ProductBase):
    pass;

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255);
    description: Optional[str] = Field(None, max_length=500);
    price: Optional[float] = Field(None, gt=0);
    quantity: Optional[int] = Field(None, ge=0);


class ProductResponse(ProductBase):
    id: UUID;

    class Config:
        from_attributes = True;