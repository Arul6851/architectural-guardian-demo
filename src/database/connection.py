"""
Database connection management.
✅ CLEAN — Data Layer only imports stdlib.
"""

import os
import logging

logger = logging.getLogger(__name__)


class DatabasePool:
    """Simple database connection pool."""

    def __init__(self, dsn: str = None):
        self.dsn = dsn or os.getenv("DATABASE_URL", "sqlite:///travelbooker.db")
        self._connections: list = []

    def get_connection(self):
        """Return a database connection from the pool."""
        logger.debug("Acquiring DB connection from pool")
        # In production this would return a real DB connection
        return {"dsn": self.dsn, "active": True}

    def release_connection(self, conn) -> None:
        """Return a connection to the pool."""
        logger.debug("Releasing DB connection back to pool")


# Module-level singleton
_pool: DatabasePool = None


def get_pool() -> DatabasePool:
    """Return the module-level connection pool (lazily initialised)."""
    global _pool
    if _pool is None:
        _pool = DatabasePool()
    return _pool
