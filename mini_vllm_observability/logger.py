from __future__ import annotations

import json
import time
from typing import Any

from .metrics import Metrics


class Logger:
    def __init__(self, metrics: Metrics):
        self.metrics = metrics
        self.events: list[dict[str, Any]] = []

    def emit(self, event_type: str, payload: dict[str, Any]) -> dict[str, Any]:
        event = {
            "type": event_type,
            "timestamp": time.time(),
            **payload,
        }
        self.update_metrics(event)
        self.events.append(event)
        print(json.dumps(event, sort_keys=True))
        return event

    def update_metrics(self, event: dict[str, Any]) -> None:
        event_type = event["type"]

        if event_type == "task_start":
            self.metrics.total_requests += 1

        if event_type == "llm_call":
            self.metrics.llm_calls += 1

        if event_type == "tool_call":
            self.metrics.tool_calls += 1

        latency = event.get("latency")
        if isinstance(latency, (int, float)):
            self.metrics.total_latency += float(latency)
