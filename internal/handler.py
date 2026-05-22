import os
import time

from core.errors import (
    PermanentError,
)

from core.plugin_logging import (
    plugin_log,
)


def execute(payload: dict):
    """
    payload example:
    {
        "msg": "example"
    }
    """

    # 기본 검증
    if not isinstance(payload, dict):
        raise PermanentError("payload must be dict")

    msg = payload.get("msg", "default message")
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    plugin_log(payload, f"[test_runner] EXECUTED at {timestamp} — msg: {msg}")
    return True