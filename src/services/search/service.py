"""
Search service for TravelBooker.
✅ CLEAN — Business Logic Layer correctly imports only from Data Layer.
"""

import json
import logging
from typing import Optional

# ✅ Allowed: search_service --> database
from src.database.models import SearchResult
from src.database.connection import get_pool

# ✅ Allowed: search_service --> cache
from src.cache.client import CacheClient

logger = logging.getLogger(__name__)

CACHE_TTL = 60  # search results cached for 60 seconds


class SearchService:
    """Searches for available travel options."""

    def __init__(self, cache: CacheClient = None):
        self._cache = cache or CacheClient()
        self._db_pool = get_pool()

    def search(self, origin: str, destination: str, date: str) -> list[SearchResult]:
        """Search for available trips and return results."""
        cache_key = f"search:{origin}:{destination}:{date}"
        cached = self._cache.get(cache_key)
        if cached:
            logger.debug("Returning cached search results for %s→%s", origin, destination)
            raw = json.loads(cached)
            return [SearchResult(**r) for r in raw]

        conn = self._db_pool.get_connection()
        # In production: query DB for available trips
        results = [
            SearchResult(destination=destination, departure=origin, price=299.0, seats=10),
            SearchResult(destination=destination, departure=origin, price=349.0, seats=5),
        ]
        serialisable = [
            {"destination": r.destination, "departure": r.departure,
             "price": r.price, "seats": r.seats}
            for r in results
        ]
        self._cache.set(cache_key, serialisable, ttl=CACHE_TTL)
        return results
