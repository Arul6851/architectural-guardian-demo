"""
UI Dashboard for TravelBooker.

🔴 DEMO VIOLATION (MINOR) — 1 violation in this file.
This file has a direct UI → Database import, bypassing the API Gateway.
The Guardian will flag this as a MINOR violation and suggest a fix.
"""

import json
import logging

# ✅ Allowed: ui --> api_gateway
from src.api.endpoints import handle_search, handle_book, handle_login

# 🔴 VIOLATION: ui --> database (FORBIDDEN)
# UI layer must never import directly from the Data Layer.
# Data access must go through the API Gateway → Business Logic → Data path.
from src.database.connection import get_pool  # <-- ARCHITECTURAL VIOLATION

logger = logging.getLogger(__name__)


class Dashboard:
    """Main UI dashboard component."""

    def __init__(self, session_token: str = None):
        self.session_token = session_token

    def login(self, email: str, password: str) -> bool:
        """Log the user in via the API gateway."""
        response = handle_login({"email": email, "password": password})
        if response["status"] == 200:
            self.session_token = response["token"]
            return True
        return False

    def search_trips(self, origin: str, destination: str, date: str) -> list:
        """Search for trips via the API gateway."""
        response = handle_search({"origin": origin, "destination": destination, "date": date})
        return response.get("results", [])

    def book_trip(self, destination: str, price: float, payment_token: str) -> dict:
        """Book a trip via the API gateway."""
        return handle_book(
            self.session_token,
            {"destination": destination, "price": price, "payment_token": payment_token},
        )

    def _debug_db_check(self) -> dict:
        """
        HACK: Developer added a direct DB check for debugging.
        This bypasses the API gateway and violates the architecture.
        The Guardian should flag this import above.
        """
        pool = get_pool()
        conn = pool.get_connection()
        logger.warning("Direct DB access from UI layer — this should not happen in production!")
        return conn
