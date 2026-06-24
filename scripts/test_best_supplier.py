from app.database.session import SessionLocal
from app.domains.sourcing.service import BestSupplierService


def main() -> None:
    db = SessionLocal()

    try:
        service = BestSupplierService(db)

        product_id = 1

        best_supplier = service.find_best_supplier(
            product_id=product_id,
        )

        if best_supplier is None:
            print("No available supplier found")
            return

        print(best_supplier)

    finally:
        db.close()


if __name__ == "__main__":
    main()