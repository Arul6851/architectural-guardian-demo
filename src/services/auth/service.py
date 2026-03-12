"""
Authentication service for TravelBooker.
✅ CLEAN — Business Logic Layer correctly imports only from Data Layer.
"""

import hashlib
import logging
from typing import Optional

# ✅ Allowed: auth_service --> database
from src.database.models import User
from src.database.connection import get_pool

# ✅ Allowed: auth_service --> cache
from src.cache.client import CacheClient

logger = logging.getLogger(__name__)

SESSION_TTL = 3600  # 1 hour


class AuthService:
    """Handles user authentication and session management."""

    def __init__(self, cache: CacheClient = None):
        self._cache = cache or CacheClient()
        self._db_pool = get_pool()

    def authenticate(self, email: str, password: str) -> Optional[str]:
        """Authenticate a user and return a session token, or None on failure."""
        conn = self._db_pool.get_connection()
        # In production: query DB for user, verify hashed password
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        logger.info("Authenticating user: %s", email)

        # Simulate successful authentication
        token = hashlib.sha256(f"{email}:{password_hash}".encode()).hexdigest()
        self._cache.set(f"session:{token}", email, ttl=SESSION_TTL)
        return token

    def verify_token(self, token: str) -> Optional[str]:
        """Verify a session token and return the associated email, or None."""
        return self._cache.get(f"session:{token}")

    def logout(self, token: str) -> None:
        """Invalidate a session token."""
        self._cache.delete(f"session:{token}")
        logger.info("Session invalidated: %s", token[:8] + "...")
