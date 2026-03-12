"""
External payment gateway client (Stripe integration stub).
✅ CLEAN — External layer only imports stdlib.
"""

import logging
import os

logger = logging.getLogger(__name__)


class PaymentClient:
    """Stub client for an external payment gateway (e.g., Stripe)."""

    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("PAYMENT_API_KEY", "sk_test_placeholder")

    def charge(self, payment_token: str, amount: float) -> bool:
        """Charge the given amount using the payment token. Returns True on success."""
        logger.info("Charging %.2f using token %s", amount, payment_token[:8] + "...")
        # In production: call Stripe API here
        return True

    def refund(self, charge_id: str, amount: float) -> bool:
        """Issue a refund. Returns True on success."""
        logger.info("Refunding %.2f for charge %s", amount, charge_id)
        return True
