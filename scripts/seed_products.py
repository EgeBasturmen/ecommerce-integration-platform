from app.database.session import SessionLocal
from app.domains.catalog.repository import ProductRepository


def main() -> None:
    db = SessionLocal()

    try:
        product_repository = ProductRepository(db)

        products = [
            {
                "sku": "BOSCH-DRILL-001",
                "name": "Bosch Professional Akülü Matkap",
                "brand": "Bosch",
                "category": "Elektrikli El Aletleri",
                "description": "18V profesyonel akülü matkap.",
            },
            {
                "sku": "MAKITA-GRINDER-001",
                "name": "Makita Avuç Taşlama",
                "brand": "Makita",
                "category": "Elektrikli El Aletleri",
                "description": "Yüksek performanslı avuç taşlama makinesi.",
            },
            {
                "sku": "DEWALT-SAW-001",
                "name": "DeWalt Daire Testere",
                "brand": "DeWalt",
                "category": "Kesici Aletler",
                "description": "Profesyonel kullanım için daire testere.",
            },
        ]

        for product_data in products:
            existing_product = product_repository.get_by_sku(
                product_data["sku"]
            )

            if existing_product:
                product_repository.update(
                    product=existing_product,
                    name=product_data["name"],
                    brand=product_data["brand"],
                    category=product_data["category"],
                    description=product_data["description"],
                )

                print(
                    f"Product updated: {existing_product.sku}"
                )

                continue

            product = product_repository.create(
                sku=product_data["sku"],
                name=product_data["name"],
                brand=product_data["brand"],
                category=product_data["category"],
                description=product_data["description"],
            )

            print(
                f"Product created: {product.id} - {product.sku}"
            )

        db.commit()

    except Exception as exc:
        db.rollback()
        print(f"Product seed failed: {exc}")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()