from sqlalchemy.orm import Session

from app.database.models.order import Order
from app.database.models.order_item import OrderItem


class OrderRepository:
    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def create(
        self,
        customer_name: str,
        supplier_id: int,
        status: str = "pending",
    ) -> Order:
        order = Order(
            customer_name=customer_name,
            supplier_id=supplier_id,
            status=status,
        )

        self.db.add(order)
        self.db.flush()
        self.db.refresh(order)

        return order

    def get_by_id(
        self,
        order_id: int,
    ):
        return (
            self.db.query(Order)
            .filter(Order.id == order_id)
            .first()
        )

    def update_status(
        self,
        order: Order,
        status: str,
    ) -> Order:
        order.status = status

        self.db.flush()
        self.db.refresh(order)

        return order
    
    def list_all(self,):
        return(
            self.db.query(Order)
            .order_by(Order.id.desc())
            .all()
        )    


class OrderItemRepository:
    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def create(
        self,
        order_id: int,
        product_id: int,
        quantity: int,
        unit_price: float,
    ) -> OrderItem:
        item = OrderItem(
            order_id=order_id,
            product_id=product_id,
            quantity=quantity,
            unit_price=unit_price,
        )

        self.db.add(item)
        self.db.flush()
        self.db.refresh(item)

        return item
    
