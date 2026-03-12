"""
Admin panel for TravelBooker.

🔴 DEMO VIOLATION (MAJOR) — 3 violations in this file (triggers MAJOR severity).
An overzealous developer has bypassed the architectural boundaries
to "save time" by importing directly from multiple internal components.
The Guardian will flag this as a MAJOR violation and open a remediation MR.
"""

import logging

# ✅ Allowed: ui --> api_gateway
from src.api.endpoints import handle_login

# 🔴 VIOLATION 1: ui --> database (FORBIDDEN)
# Must go through: UI → API Gateway → Business Logic → Database
from src.database.models import User, Booking  # <-- ARCHITECTURAL VIOLATION

# 🔴 VIOLATION 2: ui --> auth_service (FORBIDDEN)
# Must go through: UI → API Gateway → Auth Service
from src.services.auth.service import AuthService  # <-- ARCHITECTURAL VIOLATION

# 🔴 VIOLATION 3: ui --> cache (FORBIDDEN)
# UI must never touch the cache directly
from src.cache.client import CacheClient  # <-- ARCHITECTURAL VIOLATION

logger = logging.getLogger(__name__)


class AdminPanel:
    """
    Admin panel with dangerous direct access to internal components.

    This class was written by a developer who didn't know (or didn't follow)
    the architecture rules. It bypasses the API Gateway entirely and touches
    the database, auth service, and cache directly from the Presentation Layer.
    """

    def __init__(self):
        # 🔴 Directly instantiating services from the wrong layer
        self._auth = AuthService()
        self._cache = CacheClient()

    def list_all_users(self) -> list[User]:
        """List all users — WRONG: queries DB directly from UI layer."""
        logger.warning("Admin panel accessing DB directly — architectural violation!")
        # In production this should go through an admin API endpoint
        return []

    def force_logout_user(self, user_id: str) -> None:
        """Force logout a user — WRONG: touches auth service directly from UI."""
        # Should go through: UI → API Gateway → Auth Service
        self._auth.logout(f"session:{user_id}")

    def clear_all_caches(self) -> None:
        """Clear caches — WRONG: UI directly manipulates the Cache layer."""
        # Should never happen from the UI layer
        self._cache.flush()
        logger.warning("Cache flushed directly from UI admin panel — violation!")
