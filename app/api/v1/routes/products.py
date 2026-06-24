from sqlalchemy.orm import Session

from fastapi import APIRouter
from fastapi import Depends
from typing import List
from app.api.dependencies import (
    get_db,
)

from app.domains.catalog.repository import (
    ProductRepository,
)

from app.domains.catalog.schemas import (
    ProductResponse,
)

router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


@router.get(
    "",
    response_model=list[
        ProductResponse
    ],
)
def list_products(
    db: Session = Depends(
        get_db,
    ),
):
    repository = (
        ProductRepository(
            db,
        )
    )

    return (
        repository.list_all()
    )