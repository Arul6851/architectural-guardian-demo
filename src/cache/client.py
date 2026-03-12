"""
Cache client for TravelBooker.
✅ CLEAN — Data Layer only imports stdlib.
"""

import json
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class CacheClient:
    """Simple in-memory cache (production would use Redis)."""

    def __init__(self):
        self._store: dict = {}

    def get(self, key: str) -> Optional[str]:
        value = self._store.get(key)
        logger.debug("Cache %s: %s", "HIT" if value else "MISS", key)
        return value

    def set(self, key: str, value, ttl: int = 300) -> None:
        serialised = json.dumps(value) if not isinstance(value, str) else value
        self._store[key] = serialised
        logger.debug("Cache SET: %s (ttl=%ds)", key, ttl)

    def delete(self, key: str) -> None:
        self._store.pop(key, None)

    def flush(self) -> None:
        self._store.clear()
