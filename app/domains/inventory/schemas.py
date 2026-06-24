from pydantic import BaseModel


class InventoryResponse(BaseModel):
    id: int
    product_id: int
    supplier_id: int
    stock_quantity: int

    class Config:
        from_attributes = True