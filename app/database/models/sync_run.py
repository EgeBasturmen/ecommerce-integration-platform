from datetime import datetime
from typing import Optional

from sqlalchemy import String, Text, DateTime, Integer, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class SyncRun(Base):
    __tablename__ = "sync_runs"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    job_name: Mapped[str] = mapped_column(
        String(255),
        index=True,
    )

    supplier_id: Mapped[Optional[int]] = mapped_column(
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(50),
        index=True,
    )

    processed_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    success: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    error_message: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    started_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    finished_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime,
        nullable=True,
    )