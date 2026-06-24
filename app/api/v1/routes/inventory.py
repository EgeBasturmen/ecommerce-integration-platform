from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_db
from app.database.models.inventory import Inventory
from app.domains.inventory.schemas import InventoryResponse


router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"],
)


@router.get(
    "",
    response_model=List[InventoryResponse],
)
def list_inventory(
    db: Session = Depends(get_db),
):
    return db.query(Inventory).all()