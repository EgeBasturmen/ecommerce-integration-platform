from typing import Optional

from sqlalchemy.orm import Session

from app.database.models.inventory import Inventory


class InventoryRepository:
    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def get_by_product_and_supplier(
        self,
        product_id: int,
        supplier_id: int,
    ) -> Optional[Inventory]:
        return (
            self.db.query(Inventory)
            .filter(
                Inventory.product_id == product_id,
                Inventory.supplier_id == supplier_id,
            )
            .first()
        )

    def create(
        self,
        product_id: int,
        supplier_id: int,
        stock_quantity: int,
    ) -> Inventory:
        inventory = Inventory(
            product_id=product_id,
            supplier_id=supplier_id,
            stock_quantity=stock_quantity,
        )

        self.db.add(inventory)
        self.db.flush()
        self.db.refresh(inventory)

        return inventory

    def update_stock(
        self,
        inventory: Inventory,
        stock_quantity: int,
    ) -> Inventory:
        inventory.stock_quantity = stock_quantity

        self.db.flush()
        self.db.refresh(inventory)

        return inventory
    
    def decrease_stock(
        self,
        inventory,
        quantity: int,
    ):
        inventory.stock_quantity -= quantity

        self.db.flush()

        self.db.refresh(
            inventory
        )

        return inventory