from app.database.session import SessionLocal
from app.domains.suppliers.repository import SupplierRepository


def main() -> None:
    db = SessionLocal()

    try:
        supplier_repository = SupplierRepository(db)

        suppliers = [
            {
                "name": "Supplier A",
                "api_url": "https://supplier-a.local/api",
                "api_key": "supplier-a-api-key",
            },
            {
                "name": "Supplier B",
                "api_url": "https://supplier-b.local/api",
                "api_key": "supplier-b-api-key",
            },
            {
                "name": "Supplier C",
                "api_url": "https://supplier-c.local/api",
                "api_key": "supplier-c-api-key",
            },
        ]

        for supplier_data in suppliers:
            existing_supplier = supplier_repository.get_by_name(
                supplier_data["name"]
            )

            if existing_supplier:
                print(f"Supplier already exists: {existing_supplier.name}")
                continue

            supplier = supplier_repository.create(
                name=supplier_data["name"],
                api_url=supplier_data["api_url"],
                api_key=supplier_data["api_key"],
            )

            print(f"Supplier created: {supplier.id} - {supplier.name}")

        db.commit()

    except Exception as exc:
        db.rollback()
        print(f"Seed failed: {exc}")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()