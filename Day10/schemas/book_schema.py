from pydantic import BaseModel, ConfigDict
from typing import Optional


class BookBaseSchema(BaseModel):
    title: str
    author: str
    price: float
    quantity: int = 0


class BookCreateSchema(BookBaseSchema):
    pass


class BookUpdateSchema(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None


class BookResponseSchema(BookBaseSchema):
    id: int

    model_config = ConfigDict(from_attributes=True)
