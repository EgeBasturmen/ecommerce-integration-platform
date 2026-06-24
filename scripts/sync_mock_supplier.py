from app.database.session import SessionLocal

from app.domains.suppliers.repository import SupplierRepository
from app.domains.catalog.repository import ProductRepository
from app.domains.inventory.repository import InventoryRepository
from app.domains.pricing.repository import PriceRepository
from app.domains.catalog.service import ProductSyncService

from app.integrations.suppliers.clients.mock_supplier_client import (
    MockSupplierClient,
)


def main() -> None:
    db = SessionLocal()

    try:
        supplier_repository = SupplierRepository(db)
        supplier = supplier_repository.get_by_name("Supplier A")

        if supplier is None:
            raise Exception(
                "Supplier A bulunamadı. Önce seed_suppliers çalıştır."
            )

        supplier_client = MockSupplierClient()

        product_repository = ProductRepository(db)
        inventory_repository = InventoryRepository(db)
        price_repository = PriceRepository(db)

        sync_service = ProductSyncService(
            product_repository=product_repository,
            inventory_repository=inventory_repository,
            price_repository=price_repository,
        )

        supplier_products = supplier_client.fetch_products()

        for supplier_product in supplier_products:
            product = sync_service.sync_product(
                supplier_product=supplier_product,
                supplier_id=supplier.id,
            )

            print(f"Synced product: {product.id} - {product.sku}")

        db.commit()

        print("Mock supplier sync completed.")

    except Exception as exc:
        db.rollback()
        print(f"Sync failed: {exc}")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()