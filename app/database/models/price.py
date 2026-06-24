from sqlalchemy import (
    ForeignKey,
    Numeric,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from app.database.base import (
    Base,
)


class Price(Base):
    __tablename__ = "prices"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id")
    )

    supplier_id: Mapped[int] = mapped_column(
        ForeignKey("suppliers.id")
    )

    supplier_price: Mapped[float] = mapped_column(
        Numeric(12, 2)
    )

    selling_price: Mapped[float] = mapped_column(
        Numeric(12, 2)
    )