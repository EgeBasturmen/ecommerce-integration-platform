from typing import Optional

from pydantic import BaseModel


class ProductResponse(
    BaseModel,
):
    id: int

    sku: str

    name: str

    brand: Optional[str] = None

    category: Optional[str] = None

    description: Optional[str] = None

    class Config:
        from_attributes = True