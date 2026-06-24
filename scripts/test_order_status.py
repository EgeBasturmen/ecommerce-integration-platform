from app.database.session import SessionLocal

from app.domains.orders.repository import (
    OrderRepository,
    OrderItemRepository,
)

from app.domains.orders.service import OrderService

from app.domains.orders.constants import OrderStatus

from app.domains.inventory.repository import InventoryRepository

from app.domains.sourcing.service import BestSupplierService


def main() -> None:
    db = SessionLocal()

    try:
        order_service = OrderService(
            best_supplier_service=BestSupplierService(db),
            order_repository=OrderRepository(db),
            order_item_repository=OrderItemRepository(db),
            inventory_repository=InventoryRepository(db),
        )

        order = order_service.update_status(
            order_id=1,
            status=OrderStatus.SHIPPED,
        )

        db.commit()

        print(
            f"Order {order.id} updated to {order.status}"
        )

    except Exception as exc:
        db.rollback()
        print(f"Status update failed: {exc}")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()