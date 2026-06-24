from app.integrations.suppliers.clients.http_supplier_client import (
    HttpSupplierClient,
)


def main():
    client = (
        HttpSupplierClient()
    )

    products = (
        client.fetch_products()
    )

    print(
        f"Fetched {len(products)} products"
    )

    for product in products[:5]:
        print(product)


if __name__ == "__main__":
    main()