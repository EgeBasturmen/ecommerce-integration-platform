from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.domains.inventory.repository import InventoryRepository
from app.domains.orders.repository import OrderItemRepository, OrderRepository
from app.domains.orders.schemas import (
    CreateOrderRequest,
    OrderResponse,
    UpdateOrderStatusRequest,
)
from app.domains.orders.service import OrderService
from app.domains.sourcing.service import BestSupplierService


router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


def build_order_service(
    db: Session,
) -> OrderService:
    return OrderService(
        best_supplier_service=BestSupplierService(db),
        order_repository=OrderRepository(db),
        order_item_repository=OrderItemRepository(db),
        inventory_repository=InventoryRepository(db),
    )


@router.post(
    "",
    response_model=OrderResponse,
)
def create_order(
    request: CreateOrderRequest,
    db: Session = Depends(get_db),
):
    try:
        service = build_order_service(db)

        order = service.create_order(
            customer_name=request.customer_name,
            product_id=request.product_id,
            quantity=request.quantity,
        )

        db.commit()

        return order

    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )


@router.get(
    "",
    response_model=List[OrderResponse],
)
def list_orders(
    db: Session = Depends(get_db),
):
    repository = OrderRepository(db)

    return repository.list_all()


@router.get(
    "/{order_id}",
    response_model=OrderResponse,
)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
):
    repository = OrderRepository(db)

    order = repository.get_by_id(order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    return order


@router.patch(
    "/{order_id}/status",
    response_model=OrderResponse,
)
def update_order_status(
    order_id: int,
    request: UpdateOrderStatusRequest,
    db: Session = Depends(get_db),
):
    try:
        service = build_order_service(db)

        order = service.update_status(
            order_id=order_id,
            status=request.status,
        )

        db.commit()

        return order

    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )