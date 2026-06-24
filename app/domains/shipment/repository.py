from sqlalchemy.orm import Session

from app.database.models.shipment import Shipment
from app.database.models.shipment_event import ShipmentEvent


class ShipmentRepository:
    def __init__(
            self,
            db:Session,
    ):
        self.db=db

    def create(
            self,
            order_id:int,
            cargo_company:str,
            tracking_number:str,
            status:str
    )->Shipment:
        shipment=Shipment(
            order_id=order_id,
            cargo_company=cargo_company,
            tracking_number=tracking_number,
            status=status,
        )
        self.db.add(shipment)
        self.db.flush()
        self.db.refresh(shipment)

        return shipment
    def get_by_order_id(
            self,
            order_id:int,
    ):
        return(
            self.db.query(Shipment)
            .filter(Shipment.order_id==order_id).first()
        )
    def update_status(
        self,
        shipment: Shipment,
        status: str,
    ) -> Shipment:

        shipment.status = status

        self.db.flush()

        self.db.refresh(shipment)

        return shipment    
    
class ShipmentEventRepository:
    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def create(
        self,
        shipment_id: int,
        status: str,
        description: str,
    ) -> ShipmentEvent:

        event = ShipmentEvent(
            shipment_id=shipment_id,
            status=status,
            description=description,
        )

        self.db.add(event)

        self.db.flush()

        self.db.refresh(event)

        return event
        