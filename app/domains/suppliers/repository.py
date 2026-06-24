from typing import Optional

from sqlalchemy.orm import Session

from app.database.models.supplier import Supplier


class SupplierRepository:
    def __init__(
        self,
        db: Session,
    ):
        self.db = db

    def create(
        self,
        name: str,
        api_url: str,
        api_key: str,
    ) -> Supplier:
        supplier = Supplier(
            name=name,
            api_url=api_url,
            api_key=api_key,
        )

        self.db.add(supplier)
        self.db.flush()
        self.db.refresh(supplier)

        return supplier

    def get_by_name(
        self,
        name: str,
    ) -> Optional[Supplier]:
        return (
            self.db.query(Supplier)
            .filter(Supplier.name == name)
            .first()
        )

    def list_all(
        self,
    ) -> list[Supplier]:
        return (
            self.db.query(Supplier)
            .all()
        )