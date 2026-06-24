from sqlalchemy.orm import Session

from app.database.models.inventory import Inventory
from app.database.models.sync_run import (
    SyncRun,
)
from app.database.models.price import (
    Price,
)


def get_low_stock_products(
    db: Session,
    threshold: int = 10,
):
    inventories = (
        db.query(Inventory)
        .filter(
            Inventory.stock_quantity
            < threshold
        )
        .all()
    )

    results = []

    for inventory in inventories:
        results.append(
            {
                "product_id":
                    inventory.product_id,
                "stock":
                    inventory.stock_quantity,
            }
        )

    return results
def get_recent_sync_runs(
    db: Session,
    limit: int = 5,
):
    runs = (
        db.query(SyncRun)
        .order_by(
            SyncRun.started_at.desc()
        )
        .limit(limit)
        .all()
    )

    results = []

    for run in runs:
        results.append(
            {
                "job_name": run.job_name,
                "status": run.status,
                "processed_count":
                    run.processed_count,
            }
        )

    return results

def get_restock_recommendations(
    db: Session,
    threshold: int = 10,
):
    inventories = (
        db.query(Inventory)
        .filter(
            Inventory.stock_quantity
            < threshold
        )
        .all()
    )

    recommendations = []

    for inventory in inventories:
        recommendations.append(
            {
                "product_id":
                    inventory.product_id,
                "current_stock":
                    inventory.stock_quantity,
                "recommended_order":
                    50,
            }
        )

    return recommendations

def get_supplier_price_summary(
    db: Session,
):
    prices = (
        db.query(Price)
        .all()
    )

    summary = {}

    for price in prices:
        supplier_id = (
            price.supplier_id
        )

        if supplier_id not in summary:
            summary[supplier_id] = []

        summary[supplier_id].append(
            float(
                price.supplier_price
            )
        )

    results = []

    for supplier_id, values in (
        summary.items()
    ):
        avg_price = (
            sum(values)
            / len(values)
        )

        results.append(
            {
                "supplier_id":
                    supplier_id,
                "avg_price":
                    round(
                        avg_price,
                        2,
                    ),
            }
        )

    return results
