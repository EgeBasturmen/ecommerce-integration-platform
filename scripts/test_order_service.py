from app.database.session import SessionLocal

from app.domains.orders.repository import (
    OrderRepository,
    OrderItemRepository,
)

from app.domains.orders.service import (
    OrderService,
)

from app.domains.sourcing.service import (
    BestSupplierService,
)
from app.domains.inventory.repository import (
    InventoryRepository,
)


def main() -> None:
    db = SessionLocal()

    try:
        best_supplier_service = (
            BestSupplierService(db)
        )

        order_repository = (
            OrderRepository(db)
        )

        order_item_repository = (
            OrderItemRepository(db)
        )

        inventory_repository = (
            InventoryRepository(db)
        )

        order_service = (
            OrderService(
                best_supplier_service=
                    best_supplier_service,
                order_repository=
                    order_repository,
                order_item_repository=
                    order_item_repository,
                inventory_repository=
                    inventory_repository,
            )
        )

        order = (
            order_service.create_order(
                customer_name="Ege Bas",
                product_id=1,
                quantity=2,
            )
        )

        db.commit()

        print(
            f"Order created: {order.id}"
        )

    except Exception as exc:
        db.rollback()
        print(exc)
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()