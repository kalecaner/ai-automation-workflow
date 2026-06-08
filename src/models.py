"""Typed schema for an extracted invoice."""
from __future__ import annotations

from pydantic import BaseModel, Field


class LineItem(BaseModel):
    description: str = Field(description="Line item description")
    quantity: float = Field(description="Quantity ordered")
    unit_price: float = Field(description="Price per unit")


class Invoice(BaseModel):
    vendor: str = Field(description="Name of the vendor / supplier")
    invoice_number: str = Field(description="Unique invoice identifier")
    issue_date: str = Field(description="Issue date in ISO format (YYYY-MM-DD)")
    currency: str = Field(description="ISO currency code, e.g. USD")
    total: float = Field(description="Stated invoice total")
    line_items: list[LineItem] = Field(
        default_factory=list, description="Individual line items on the invoice"
    )
