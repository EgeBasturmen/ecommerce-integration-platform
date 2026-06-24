from datetime import datetime
from typing import Optional

from sqlalchemy.orm import Session

from app.database.models.sync_run import SyncRun


class SyncRunRepository:
    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def start_run(
        self,
        job_name: str,
        supplier_id: Optional[int] = None,
    ) -> SyncRun:
        sync_run = SyncRun(
            job_name=job_name,
            supplier_id=supplier_id,
            status="running",
            processed_count=0,
            success=False,
            started_at=datetime.utcnow(),
        )

        self.db.add(sync_run)
        self.db.flush()
        self.db.refresh(sync_run)

        return sync_run

    def mark_success(
        self,
        sync_run: SyncRun,
        processed_count: int,
    ) -> SyncRun:
        sync_run.status = "success"
        sync_run.success = True
        sync_run.processed_count = processed_count
        sync_run.finished_at = datetime.utcnow()

        self.db.flush()
        self.db.refresh(sync_run)

        return sync_run

    def mark_failed(
        self,
        sync_run: SyncRun,
        error_message: str,
    ) -> SyncRun:
        sync_run.status = "failed"
        sync_run.success = False
        sync_run.error_message = error_message
        sync_run.finished_at = datetime.utcnow()

        self.db.flush()
        self.db.refresh(sync_run)

        return sync_run
    
    def list_runs(
        self,
    ) -> list[SyncRun]:

        return (
            self.db.query(
                SyncRun
            )
            .order_by(
                SyncRun.id.desc()
            )
            .all()
        )   