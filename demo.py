from __future__ import annotations

import json
import time

from mini_vllm_observability import Logger, Metrics, export_metrics, observe_llm, observe_tool


metrics = Metrics()
logger = Logger(metrics)


@observe_llm(logger)
def mock_llm(prompt: str) -> str:
    time.sleep(0.01)
    return f"answer:{prompt}"


@observe_tool(logger)
def mock_tool(name: str) -> str:
    time.sleep(0.005)
    return f"tool:{name}"


def run_task(task_id: str) -> None:
    logger.emit(
        "task_start",
        {
            "task_id": task_id,
            "status": "started",
        },
    )

    mock_llm("hello")
    mock_tool("search")

    logger.emit(
        "task_end",
        {
            "task_id": task_id,
            "status": "success",
        },
    )


if __name__ == "__main__":
    run_task("task-1")
    print(json.dumps(export_metrics(metrics), sort_keys=True))
