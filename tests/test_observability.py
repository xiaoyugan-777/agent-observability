from __future__ import annotations

import unittest

from mini_vllm_observability import Logger, Metrics, export_metrics, observe_llm, observe_tool


class ObservabilityTests(unittest.TestCase):
    def test_logger_updates_metrics_from_events(self) -> None:
        metrics = Metrics()
        logger = Logger(metrics)

        logger.emit("task_start", {"task_id": "t1", "status": "started"})
        logger.emit("llm_call", {"task_id": "t1", "latency": 0.2, "status": "success"})
        logger.emit("tool_call", {"task_id": "t1", "latency": 0.1, "status": "success"})
        logger.emit("task_end", {"task_id": "t1", "status": "success"})

        exported = export_metrics(metrics)

        self.assertEqual(exported["total_requests"], 1)
        self.assertEqual(exported["llm_calls"], 1)
        self.assertEqual(exported["tool_calls"], 1)
        self.assertEqual(exported["avg_latency"], 0.30000000000000004)

    def test_instrumentation_emits_llm_and_tool_events(self) -> None:
        metrics = Metrics()
        logger = Logger(metrics)

        @observe_llm(logger)
        def llm() -> str:
            return "ok"

        @observe_tool(logger)
        def tool() -> str:
            return "ok"

        logger.emit("task_start", {"task_id": "t2", "status": "started"})
        llm()
        tool()

        self.assertEqual(metrics.total_requests, 1)
        self.assertEqual(metrics.llm_calls, 1)
        self.assertEqual(metrics.tool_calls, 1)
        self.assertEqual(len(logger.events), 3)


if __name__ == "__main__":
    unittest.main()
