from fastapi import APIRouter
from app.api.v1.routes.inventory import router as inventory_router
from app.api.v1.routes.products import (
    router as products_router,
)
from app.api.v1.routes.sync import (
    router as sync_router,
)
from app.api.v1.routes.sync_runs import (
    router as sync_runs_router,
)
from app.api.v1.routes.orders import (
    router as orders_router,
)

from app.api.v1.routes.webhooks import router as webhooks_router
api_router = APIRouter()

api_router.include_router(
    products_router,
)

api_router.include_router(inventory_router)

api_router.include_router(
    sync_router,
)
api_router.include_router(
    sync_runs_router,
)
api_router.include_router(
    orders_router,
)

api_router.include_router(webhooks_router)