# Mini vLLM Observability

A minimal observability foundation modeled after vLLM-style metrics design:

- task-level and system-level metrics
- metrics and events kept separate
- one unified event emission path via `Logger.emit(...)`

## Structure

- `mini_vllm_observability/metrics.py`: metrics aggregator and exporter
- `mini_vllm_observability/logger.py`: unified event emission
- `mini_vllm_observability/instrumentation.py`: decorators for LLM and tool observation
- `demo.py`: runnable example

## Run

```bash
python3 demo.py
```
