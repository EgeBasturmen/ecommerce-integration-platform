from typing import Optional

from sqlalchemy.orm import Session

from app.database.models.price import Price


class PriceRepository:
    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def get_by_product_and_supplier(
        self,
        product_id: int,
        supplier_id: int,
    ) -> Optional[Price]:
        return (
            self.db.query(Price)
            .filter(
                Price.product_id == product_id,
                Price.supplier_id == supplier_id,
            )
            .first()
        )

    def create(
        self,
        product_id: int,
        supplier_id: int,
        supplier_price: float,
        selling_price: float,
    ) -> Price:
        price = Price(
            product_id=product_id,
            supplier_id=supplier_id,
            supplier_price=supplier_price,
            selling_price=selling_price,
        )

        self.db.add(price)

        self.db.flush()
        self.db.refresh(price)

        return price

    def update_prices(
        self,
        price: Price,
        supplier_price: float,
        selling_price: float,
    ) -> Price:
        price.supplier_price = supplier_price
        price.selling_price = selling_price

        self.db.flush()
        self.db.refresh(price)

        return price    