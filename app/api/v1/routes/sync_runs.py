from typing import List

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_db

from app.domains.sync.repository import (
    SyncRunRepository,
)

from app.domains.sync.schemas import (
    SyncRunResponse,
)

router = APIRouter(
    prefix="/sync-runs",
    tags=["Sync Runs"],
)


@router.get(
    "",
    response_model=List[
        SyncRunResponse
    ],
)
def list_sync_runs(
    db: Session = Depends(
        get_db,
    ),
):
    repository = (
        SyncRunRepository(db)
    )

    return (
        repository.list_runs()
    )