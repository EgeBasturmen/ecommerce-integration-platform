from app.domains.shipment.repository import (
    ShipmentRepository,
    ShipmentEventRepository,
)


class ShipmentService:

    def __init__(
        self,
        shipment_repository: ShipmentRepository,
        shipment_event_repository: ShipmentEventRepository,
    ):
        self.shipment_repository = shipment_repository
        self.shipment_event_repository = (
            shipment_event_repository
        )

    def create_shipment(
        self,
        order_id: int,
        cargo_company: str,
        tracking_number: str,
        status: str,
    ):

        shipment = (
            self.shipment_repository.create(
                order_id=order_id,
                cargo_company=cargo_company,
                tracking_number=tracking_number,
                status=status,
            )
        )

        self.shipment_event_repository.create(
            shipment_id=shipment.id,
            status=status,
            description="Shipment created",
        )

        return shipment