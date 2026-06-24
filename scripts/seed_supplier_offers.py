from app.database.session import SessionLocal

from app.domains.suppliers.repository import SupplierRepository
from app.domains.catalog.repository import ProductRepository
from app.domains.inventory.repository import InventoryRepository
from app.domains.pricing.repository import PriceRepository


def main() -> None:
    db = SessionLocal()

    try:
        supplier_repository = SupplierRepository(db)
        product_repository = ProductRepository(db)
        inventory_repository = InventoryRepository(db)
        price_repository = PriceRepository(db)

        product = product_repository.get_by_sku(
            "BOSCH-DRILL-001"
        )

        if product is None:
            raise Exception("Product not found: BOSCH-DRILL-001")

        offers = [
            {
                "supplier_name": "Supplier A",
                "stock_quantity": 5,
                "supplier_price": 5200.00,
                "selling_price": 6240.00,
            },
            {
                "supplier_name": "Supplier B",
                "stock_quantity": 25,
                "supplier_price": 4900.00,
                "selling_price": 5880.00,
            },
            {
                "supplier_name": "Supplier C",
                "stock_quantity": 0,
                "supplier_price": 4700.00,
                "selling_price": 5640.00,
            },
        ]

        for offer in offers:
            supplier = supplier_repository.get_by_name(
                offer["supplier_name"]
            )

            if supplier is None:
                raise Exception(
                    f"Supplier not found: {offer['supplier_name']}"
                )

            inventory = (
                inventory_repository.get_by_product_and_supplier(
                    product_id=product.id,
                    supplier_id=supplier.id,
                )
            )

            if inventory is None:
                inventory_repository.create(
                    product_id=product.id,
                    supplier_id=supplier.id,
                    stock_quantity=offer["stock_quantity"],
                )
            else:
                inventory_repository.update_stock(
                    inventory=inventory,
                    stock_quantity=offer["stock_quantity"],
                )

            price = price_repository.get_by_product_and_supplier(
                product_id=product.id,
                supplier_id=supplier.id,
            )

            if price is None:
                price_repository.create(
                    product_id=product.id,
                    supplier_id=supplier.id,
                    supplier_price=offer["supplier_price"],
                    selling_price=offer["selling_price"],
                )
            else:
                price_repository.update_prices(
                    price=price,
                    supplier_price=offer["supplier_price"],
                    selling_price=offer["selling_price"],
                )

            print(
                f"Offer seeded: {offer['supplier_name']} "
                f"stock={offer['stock_quantity']} "
                f"price={offer['supplier_price']}"
            )

        db.commit()

    except Exception as exc:
        db.rollback()
        print(f"Seed supplier offers failed: {exc}")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()