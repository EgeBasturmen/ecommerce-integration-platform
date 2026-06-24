from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.domains.orders.repository import OrderRepository
from typing import Optional

router = APIRouter(
    prefix="/webhooks",
    tags=["Webhooks"],
)


class ShipmentStatusWebhookRequest(BaseModel):
    order_id: int
    status: str
    tracking_number: Optional[str] = None
    cargo_company: Optional[str] = None


@router.post("/shipment-status")
def shipment_status_webhook(
    request: ShipmentStatusWebhookRequest,
    db: Session = Depends(get_db),
):
    repository = OrderRepository(db)

    order = repository.get_by_id(
        request.order_id,
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    repository.update_status(
        order=order,
        status=request.status,
    )

    db.commit()

    return {
        "message": "Webhook processed",
        "order_id": order.id,
        "new_status": order.status,
        "tracking_number": request.tracking_number,
        "cargo_company": request.cargo_company,
    }