from abc import ABC, abstractmethod

from app.domains.suppliers.models import (
    SupplierOrderResponse,
)


class SupplierClient(ABC):

    @abstractmethod
    def fetch_products(
        self,
    ):
        pass

    @abstractmethod
    def create_order(
        self,
        sku: str,
        quantity: int,
    ) -> SupplierOrderResponse:
        pass