"""Support routing. The source system guarantees the meaning of documented queue codes."""

from collections.abc import Callable

DOCUMENTED_QUEUES = {"DL": "delivery", "RT": "returns"}
ROUTER_MODEL = "full"


def route(queue_code: str | None, text: str, classify: Callable[[str, str], str]) -> str:
    return classify(ROUTER_MODEL, text)
