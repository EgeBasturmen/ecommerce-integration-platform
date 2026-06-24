from typing import Optional

from pydantic import BaseModel


class SyncRunResponse(
    BaseModel,
):
    id: int

    job_name: str

    supplier_id: Optional[int]

    status: str

    processed_count: int

    success: bool

    error_message: Optional[str]

    class Config:
        from_attributes = True