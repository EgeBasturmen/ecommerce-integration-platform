from app.domains.catalog.service import SupplierProduct
from app.integrations.suppliers.base import SupplierClient
from uuid import uuid4

from app.domains.suppliers.models import (
    SupplierOrderResponse,)

class MockSupplierClient(SupplierClient):
    def fetch_products(
        self,
    ) -> list[SupplierProduct]:
        return [
            SupplierProduct(
                sku="BOSCH-DRILL-001",
                name="Bosch Professional Akülü Matkap 18V - API",
                brand="Bosch",
                category="Elektrikli El Aletleri",
                description="Mock supplier API üzerinden gelen ürün.",
                stock_quantity=55,
                supplier_price=5400.00,
            ),
            SupplierProduct(
                sku="MAKITA-GRINDER-001",
                name="Makita Avuç Taşlama 750W - API",
                brand="Makita",
                category="Elektrikli El Aletleri",
                description="Mock supplier API üzerinden güncellendi.",
                stock_quantity=12,
                supplier_price=3300.00,
            ),
            SupplierProduct(
                sku="STANLEY-HAMMER-001",
                name="Stanley Çekiç",
                brand="Stanley",
                category="El Aletleri",
                description="Yeni tedarikçi ürünü.",
                stock_quantity=120,
                supplier_price=450.00,
            ),
        ]
    def create_order(
        self,
        sku: str,
        quantity: int,
    ) -> SupplierOrderResponse:

        return SupplierOrderResponse(
            supplier_order_number=f"SUP-{uuid4().hex[:8]}",
            tracking_number=f"TRK-{uuid4().hex[:10]}",
            cargo_company="Yurtiçi Kargo",
            status="created",
        )    