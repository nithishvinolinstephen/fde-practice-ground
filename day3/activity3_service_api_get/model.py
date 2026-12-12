# Pydantic models for invoice data.
# invoice_id and vendor_name: non-empty strings; amount: float > 0;
# status: one of PENDING, PAID, CANCELLED.
from pydantic import BaseModel, Field, field_validator


class Address(BaseModel):
    street: str = Field(min_length=1)
    city: str = Field(min_length=1)
    state: str = Field(min_length=1)
    zip: str = Field(min_length=1)


class Invoice(BaseModel):
    invoice_id: str = Field(min_length=1)
    vendor_name: str = Field(min_length=1)
    amount: float = Field(gt=0)
    status: str

    @field_validator("status")
    @classmethod
    def status_must_be_valid(cls, v):
        if v not in ("PENDING", "PAID", "CANCELLED"):
            raise ValueError("Status must be one of PENDING, PAID, or CANCELLED")
        return v


class InvoiceWithAddress(Invoice):
    address: Address
