from fastapi import APIRouter

from app.workers.jobs.product_sync_job import (
    product_sync_job,
)


router = APIRouter(
    prefix="/sync",
    tags=["Sync"],
)


@router.post(
    "/products",
)
def sync_products():
    product_sync_job()

    return {
        "message": "Product sync completed",
        "status": "success",
    }