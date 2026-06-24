from sqlalchemy.orm import Session

from app.database.models.inventory import (
    Inventory,
)

from app.database.models.price import (
    Price,
)


class BestSupplierService:
    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def find_best_supplier(
        self,
        product_id: int,
    ):
        candidates = (
            self.db.query(
                Price,
                Inventory,
            )
            .join(
                Inventory,
                (
                    Price.product_id
                    == Inventory.product_id
                )
                &
                (
                    Price.supplier_id
                    == Inventory.supplier_id
                ),
            )
            .filter(
                Price.product_id
                == product_id,
                Inventory.stock_quantity > 0,
            )
            .all()
        )

        if not candidates:
            return None

        best = min(
            candidates,
            key=lambda item:
                item[0].supplier_price,
        )

        return {
            "supplier_id":
                best[0].supplier_id,
            "supplier_price":
                float(
                    best[0].supplier_price
                ),
            "stock":
                best[1].stock_quantity,
        }

    def find_best_supplier_inventory(
        self,
        product_id: int,
    ):
        candidates = (
            self.db.query(
                Price,
                Inventory,
            )
            .join(
                Inventory,
                (
                    Price.product_id
                    == Inventory.product_id
                )
                &
                (
                    Price.supplier_id
                    == Inventory.supplier_id
                ),
            )
            .filter(
                Price.product_id
                == product_id,
                Inventory.stock_quantity > 0,
            )
            .all()
        )

        if not candidates:
            return None

        best = min(
            candidates,
            key=lambda item:
                item[0].supplier_price,
        )

        return best