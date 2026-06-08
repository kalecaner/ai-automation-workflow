"""Deterministic business rules that decide whether an invoice is auto-approved.

Keeping these rules separate from the LLM extraction makes the decision
auditable and testable — the model proposes data, the rules dispose.
"""
from __future__ import annotations

from dataclasses import dataclass

from .models import Invoice


@dataclass(frozen=True)
class ApprovalResult:
    approved: bool
    reason: str


def evaluate(invoice: Invoice, auto_approve_threshold: float) -> ApprovalResult:
    if not invoice.vendor or not invoice.invoice_number:
        return ApprovalResult(False, "Missing required fields (vendor or invoice number).")

    if invoice.line_items:
        computed = sum(item.quantity * item.unit_price for item in invoice.line_items)
        if abs(computed - invoice.total) > 0.01:
            return ApprovalResult(
                False,
                f"Total mismatch: stated {invoice.total:.2f}, computed {computed:.2f}.",
            )

    if invoice.total > auto_approve_threshold:
        return ApprovalResult(
            False,
            f"Amount {invoice.total:.2f} exceeds the auto-approve threshold; needs human review.",
        )

    return ApprovalResult(True, "All checks passed; auto-approved.")
