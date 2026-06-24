from sqlalchemy import (
    String,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from app.database.base import (
    Base,
)


class Supplier(Base):
    __tablename__ = "suppliers"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    name: Mapped[str] = mapped_column(
        String(255),
        unique=True,
    )

    api_url: Mapped[str] = mapped_column(
        String(500),
    )

    api_key: Mapped[str] = mapped_column(
        String(500),
    )