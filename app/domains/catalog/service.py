from dataclasses import dataclass
from typing import Optional

from app.domains.catalog.repository import ProductRepository
from app.domains.inventory.repository import InventoryRepository
from app.domains.pricing.repository import PriceRepository


@dataclass
class SupplierProduct:
    sku: str
    name: str
    stock_quantity: int
    supplier_price: float
    brand: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None


class ProductSyncService:
    def __init__(
        self,
        product_repository: ProductRepository,
        inventory_repository: InventoryRepository,
        price_repository: PriceRepository,
    ):
        self.product_repository = product_repository
        self.inventory_repository = inventory_repository
        self.price_repository = price_repository

    def calculate_selling_price(
        self,
        supplier_price: float,
    ) -> float:
        margin = 0.20

        return round(
            supplier_price * (1 + margin),
            2,
        )

    def sync_product(
        self,
        supplier_product: SupplierProduct,
        supplier_id: int,
    ):
        product = self.product_repository.get_by_sku(
            supplier_product.sku,
        )

        if product is None:
            product = self.product_repository.create(
                sku=supplier_product.sku,
                name=supplier_product.name,
                brand=supplier_product.brand,
                category=supplier_product.category,
                description=supplier_product.description,
            )
        else:
            product = self.product_repository.update(
                product=product,
                name=supplier_product.name,
                brand=supplier_product.brand,
                category=supplier_product.category,
                description=supplier_product.description,
            )

        inventory = (
            self.inventory_repository.get_by_product_and_supplier(
                product_id=product.id,
                supplier_id=supplier_id,
            )
        )

        if inventory is None:
            self.inventory_repository.create(
                product_id=product.id,
                supplier_id=supplier_id,
                stock_quantity=supplier_product.stock_quantity,
            )
        else:
            self.inventory_repository.update_stock(
                inventory=inventory,
                stock_quantity=supplier_product.stock_quantity,
            )

        selling_price = self.calculate_selling_price(
            supplier_product.supplier_price,
        )

        price = self.price_repository.get_by_product_and_supplier(
            product_id=product.id,
            supplier_id=supplier_id,
        )

        if price is None:
            self.price_repository.create(
                product_id=product.id,
                supplier_id=supplier_id,
                supplier_price=supplier_product.supplier_price,
                selling_price=selling_price,
            )
        else:
            self.price_repository.update_prices(
                price=price,
                supplier_price=supplier_product.supplier_price,
                selling_price=selling_price,
            )

        return product