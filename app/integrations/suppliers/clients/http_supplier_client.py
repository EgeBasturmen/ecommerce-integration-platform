import httpx

from app.domains.catalog.service import (
    SupplierProduct,
)

from app.integrations.suppliers.base import (
    SupplierClient,
)


class HttpSupplierClient(
    SupplierClient,
):
    BASE_URL = (
        "https://dummyjson.com"
    )

    def fetch_products(
        self,
    ) -> list[SupplierProduct]:

        response = httpx.get(
            f"{self.BASE_URL}/products",
            timeout=10,
        )

        response.raise_for_status()

        data = response.json()

        products: list[
            SupplierProduct
        ] = []

        for item in data[
            "products"
        ]:

            products.append(
                SupplierProduct(
                    sku=str(
                        item["id"]
                    ),
                    name=item[
                        "title"
                    ],
                    brand=item.get(
                        "brand"
                    ),
                    category=item.get(
                        "category"
                    ),
                    description=item.get(
                        "description"
                    ),
                    stock_quantity=item.get(
                        "stock",
                        0,
                    ),
                    supplier_price=float(
                        item["price"]
                    ),
                )
            )

        return products