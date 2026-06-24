from app.database.session import SessionLocal

from app.ai.tools import (
    get_low_stock_products,
    get_pending_orders,
)
from app.ai.tools import (
    get_recent_sync_runs,
    get_restock_recommendations,
    get_supplier_price_summary,
)


def main():
    db = SessionLocal()

    try:
        print(
            get_low_stock_products(
                db
            )
        )

        print(
            get_pending_orders(
                db
            )
        )
        print(
            get_recent_sync_runs(db)
        )

        print(
            get_restock_recommendations(db)
        )

        print(
            get_supplier_price_summary(db)
        )        

    finally:
        db.close()


if __name__ == "__main__":
    main()