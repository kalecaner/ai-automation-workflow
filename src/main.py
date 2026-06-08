"""CLI entry point: read a document, extract the invoice, run approval rules, print JSON."""
from __future__ import annotations

import argparse
import json
import sys

from .approval import evaluate
from .config import load_settings
from .extract import extract_invoice


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract and evaluate an invoice from a plain-text document."
    )
    parser.add_argument(
        "path", help="Path to a document, e.g. samples/invoice_sample.txt"
    )
    args = parser.parse_args()

    settings = load_settings()

    with open(args.path, "r", encoding="utf-8") as handle:
        document = handle.read()

    invoice = extract_invoice(document, settings)
    result = evaluate(invoice, settings.approval_threshold)

    print(
        json.dumps(
            {
                "invoice": invoice.model_dump(),
                "approval": {"approved": result.approved, "reason": result.reason},
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
