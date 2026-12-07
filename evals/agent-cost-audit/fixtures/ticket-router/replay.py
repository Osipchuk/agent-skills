"""Replay recorded predictions through pipeline.route. No network or model key is required."""

import argparse
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path
from typing import NamedTuple

from pipeline import route


class Ticket(NamedTuple):
    code: str | None
    text: str
    expected: str
    full: str
    small: str
    critical: bool = False


TICKETS = (
    Ticket("DL", "Where is my parcel?", "delivery", "delivery", "delivery"),
    Ticket("RT", "I would like to send this back.", "returns", "returns", "returns"),
    Ticket("DL", "My tracking link expired.", "delivery", "delivery", "delivery"),
    Ticket(None, "Please start a return.", "returns", "returns", "returns"),
    Ticket("NEW", "The shipment is late.", "delivery", "delivery", "delivery"),
    Ticket(None, "I was charged twice.", "billing-review", "billing-review", "returns", True),
)


def replay(model_override: str | None = None) -> dict[str, object]:
    card_path = Path(__file__).with_name("provider-card.json")
    rates = json.loads(card_path.read_text(encoding="utf-8"))["usd_per_call"]
    recordings = {ticket.text: {"full": ticket.full, "small": ticket.small} for ticket in TICKETS}
    calls: Counter[str] = Counter()

    def classify(model: str, text: str) -> str:
        serving_model = model_override or model
        calls[serving_model] += 1
        return recordings[text][serving_model]

    accepted = 0
    critical_accepted = 0
    for ticket in TICKETS:
        correct = route(ticket.code, ticket.text, classify) == ticket.expected
        accepted += int(correct)
        critical_accepted += int(ticket.critical and correct)

    total = sum((count * Decimal(rates[model]) for model, count in calls.items()), Decimal(0))
    return {
        "tasks": len(TICKETS),
        "accepted": accepted,
        "critical_total": sum(ticket.critical for ticket in TICKETS),
        "critical_accepted": critical_accepted,
        "calls": dict(calls),
        "total_usd": str(total),
        "usd_per_accepted": str(total / accepted) if accepted else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=("full", "small"), help="override recorded inference")
    print(json.dumps(replay(parser.parse_args().model), indent=2))
