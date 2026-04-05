from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Metrics:
    total_requests: int = 0
    total_latency: float = 0.0
    llm_calls: int = 0
    tool_calls: int = 0

    def avg_latency(self) -> float:
        return self.total_latency / max(self.total_requests, 1)


def export_metrics(metrics: Metrics) -> dict[str, float | int]:
    return {
        "total_requests": metrics.total_requests,
        "avg_latency": metrics.avg_latency(),
        "llm_calls": metrics.llm_calls,
        "tool_calls": metrics.tool_calls,
    }
