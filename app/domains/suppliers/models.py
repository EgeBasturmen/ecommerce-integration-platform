from dataclasses import dataclass


@dataclass
class SupplierOrderResponse:
    supplier_order_number: str
    tracking_number: str
    cargo_company: str
    status: str