"""
Extended search module for TravelBooker.

🔴 DEMO VIOLATION (MINOR) — 1 violation in this file.
The search service imports from the payment gateway, which it has no business with.
This is a cross-service boundary violation at the Business Logic layer.
The Guardian will flag this as a MINOR violation with a suggestion to remove the import.
"""

import logging

# ✅ Allowed: search_service --> database
from src.database.models import SearchResult
from src.database.connection import get_pool

# ✅ Allowed: search_service --> cache
from src.cache.client import CacheClient

# 🔴 VIOLATION: search_service --> external_payment (FORBIDDEN)
# The search service has no business with payment processing.
# Only booking_service is allowed to import external_payment.
from src.external.payment.client import PaymentClient  # <-- ARCHITECTURAL VIOLATION

logger = logging.getLogger(__name__)


class PricedSearchService:
    """
    Extended search that also validates payment methods.

    Note: This design is architecturally incorrect. The payment validation
    should happen in the BookingService after the user selects a result,
    not during the search phase.
    """

    def __init__(self):
        self._cache = CacheClient()
        self._db_pool = get_pool()
        # 🔴 Search service should not know about payments
        self._payment = PaymentClient()

    def search_with_payment_check(
        self, origin: str, destination: str, date: str, payment_token: str
    ) -> list[SearchResult]:
        """Search and validate payment in one step — architecturally wrong."""
        # Validate payment token (should be done by BookingService instead)
        if not self._payment.charge(payment_token, 0.01):  # test charge
            logger.warning("Payment validation failed during search")
            return []

        conn = self._db_pool.get_connection()
        return [
            SearchResult(destination=destination, departure=origin, price=299.0, seats=8),
        ]
