from app.core.logging import logger

from app.database.session import SessionLocal

from app.domains.suppliers.repository import (
    SupplierRepository,
)

from app.domains.catalog.repository import (
    ProductRepository,
)

from app.domains.inventory.repository import (
    InventoryRepository,
)

from app.domains.pricing.repository import (
    PriceRepository,
)

from app.domains.sync.repository import (
    SyncRunRepository,
)

from app.domains.catalog.service import (
    ProductSyncService,
)

from app.integrations.suppliers.clients.http_supplier_client import (
    HttpSupplierClient,
)


def product_sync_job() -> None:
    db = SessionLocal()

    try:
        logger.info(
            "Product sync job started"
        )

        supplier_repository = (
            SupplierRepository(db)
        )

        supplier = (
            supplier_repository.get_by_name(
                "Mock Supplier"
            )
        )

        if supplier is None:
            logger.warning(
                "Supplier not found"
            )
            return

        sync_run_repository = (
            SyncRunRepository(db)
        )

        sync_run = (
            sync_run_repository.start_run(
                job_name="product_sync",
                supplier_id=supplier.id,
            )
        )   
            
        

        supplier_client = (
            HttpSupplierClient()
        )

        product_repository = (
            ProductRepository(db)
        )

        inventory_repository = (
            InventoryRepository(db)
        )

        price_repository = (
            PriceRepository(db)
        )

        sync_service = (
            ProductSyncService(
                product_repository=
                    product_repository,
                inventory_repository=
                    inventory_repository,
                price_repository=
                    price_repository,
            )
        )

        supplier_products = (
            supplier_client.fetch_products()
        )

        logger.info(
            f"Fetched "
            f"{len(supplier_products)} "
            f"products from supplier"
        )

        for supplier_product in (
            supplier_products
        ):
            sync_service.sync_product(
                supplier_product=
                    supplier_product,
                supplier_id=
                    supplier.id,
            )

        sync_run_repository.mark_success(
            sync_run=sync_run,
            processed_count=len(
                supplier_products
            ),
        )

        db.commit()

        logger.info(
            f"Successfully synced "
            f"{len(supplier_products)} "
            f"products"
        )

    except Exception as exc:

        if "sync_run" in locals():

            sync_run_repository.mark_failed(
                sync_run=sync_run,
                error_message=str(exc),
            )

            db.commit()

        db.rollback()

        logger.exception(
            f"Sync failed: {exc}"
        )

    finally:
        db.close()