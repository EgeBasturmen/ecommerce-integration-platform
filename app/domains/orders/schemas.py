from pydantic import BaseModel


class CreateOrderRequest(BaseModel):
    customer_name: str
    product_id: int
    quantity: int


class UpdateOrderStatusRequest(BaseModel):
    status: str


class OrderResponse(BaseModel):
    id: int
    customer_name: str
    supplier_id: int
    status: str

    class Config:
        from_attributes = True