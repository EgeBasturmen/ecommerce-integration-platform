from app.domains.orders.repository import (
    OrderRepository,
    OrderItemRepository,
)

from app.domains.sourcing.service import (
    BestSupplierService,
)

from app.domains.inventory.repository import (
    InventoryRepository,
)


class OrderService:
    def __init__(
        self,
        best_supplier_service: BestSupplierService,
        order_repository: OrderRepository,
        order_item_repository: OrderItemRepository,
        inventory_repository: InventoryRepository,
    ):
        self.best_supplier_service = best_supplier_service
        self.order_repository = order_repository
        self.order_item_repository = order_item_repository
        self.inventory_repository = inventory_repository

    def create_order(
        self,
        customer_name: str,
        product_id: int,
        quantity: int,
    ):
        best_supplier_data = (
            self.best_supplier_service
            .find_best_supplier_inventory(
                product_id=product_id,
            )
        )

        if best_supplier_data is None:
            raise Exception("No supplier available")

        price = best_supplier_data[0]
        inventory = best_supplier_data[1]

        if inventory.stock_quantity < quantity:
            raise Exception("Insufficient stock")

        self.inventory_repository.decrease_stock(
            inventory=inventory,
            quantity=quantity,
        )

        order = self.order_repository.create(
            customer_name=customer_name,
            supplier_id=price.supplier_id,
        )

        self.order_item_repository.create(
            order_id=order.id,
            product_id=product_id,
            quantity=quantity,
            unit_price=float(price.supplier_price),
        )

        return order

    def update_status(
        self,
        order_id: int,
        status: str,
    ):
        order = self.order_repository.get_by_id(
            order_id=order_id,
        )

        if order is None:
            raise Exception("Order not found")

        return self.order_repository.update_status(
            order=order,
            status=status,
        )