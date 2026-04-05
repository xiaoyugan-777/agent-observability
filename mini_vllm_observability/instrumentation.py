from __future__ import annotations

import time
from functools import wraps
from typing import Any, Callable

from .logger import Logger


def observe_llm(logger: Logger) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def wrapper(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def inner(*args: Any, **kwargs: Any) -> Any:
            start = time.time()
            try:
                result = func(*args, **kwargs)
                logger.emit(
                    "llm_call",
                    {
                        "latency": time.time() - start,
                        "status": "success",
                    },
                )
                return result
            except Exception:
                logger.emit(
                    "llm_call",
                    {
                        "latency": time.time() - start,
                        "status": "error",
                    },
                )
                raise

        return inner

    return wrapper


def observe_tool(logger: Logger) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def wrapper(func: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(func)
        def inner(*args: Any, **kwargs: Any) -> Any:
            start = time.time()
            try:
                result = func(*args, **kwargs)
                logger.emit(
                    "tool_call",
                    {
                        "latency": time.time() - start,
                        "status": "success",
                    },
                )
                return result
            except Exception:
                logger.emit(
                    "tool_call",
                    {
                        "latency": time.time() - start,
                        "status": "error",
                    },
                )
                raise

        return inner

    return wrapper
