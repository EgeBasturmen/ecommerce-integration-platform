from typing import Optional

from sqlalchemy.orm import Session

from app.database.models.product import Product


class ProductRepository:
    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def create(
        self,
        sku: str,
        name: str,
        brand: Optional[str] = None,
        category: Optional[str] = None,
        description: Optional[str] = None,
    ) -> Product:

        product = Product(
            sku=sku,
            name=name,
            brand=brand,
            category=category,
            description=description,
        )

        self.db.add(product)

        self.db.flush()
        self.db.refresh(product)

        return product

    def get_by_sku(
        self,
        sku: str,
    ) -> Optional[Product]:

        return (
            self.db.query(Product)
            .filter(Product.sku == sku)
            .first()
        )

    def get_by_id(
        self,
        product_id: int,
    ) -> Optional[Product]:

        return (
            self.db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

    def list_all(
        self,
    ) -> list[Product]:

        return (
            self.db.query(Product)
            .all()
        )

    def update(
        self,
        product: Product,
        name: str,
        brand: Optional[str],
        category: Optional[str],
        description: Optional[str],
    ) -> Product:

        product.name = name
        product.brand = brand
        product.category = category
        product.description = description

        self.db.flush()
        self.db.refresh(product)

        return product