from typing import Optional

from pydantic import BaseModel, Field


class InvoiceIn(BaseModel):
    """What a client sends. The approval is worked out by the service."""

    invoice_id: str = Field(min_length=1)
    vendor: Optional[str] = None
    amount: float = Field(gt=0)
    status: str = "PENDING"


class Invoice(InvoiceIn):
    """What the API returns: the stored row, including its approval."""

    approval: str
