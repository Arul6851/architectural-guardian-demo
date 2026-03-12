"""
Booking service for TravelBooker.
✅ CLEAN — Business Logic Layer correctly imports only from Data Layer and External.
"""

import logging
import uuid
from typing import Optional

# ✅ Allowed: booking_service --> database
from src.database.models import Booking
from src.database.connection import get_pool

# ✅ Allowed: booking_service --> cache
from src.cache.client import CacheClient

# ✅ Allowed: booking_service --> external_payment
from src.external.payment.client import PaymentClient

logger = logging.getLogger(__name__)


class BookingService:
    """Handles travel bookings and payment processing."""

    def __init__(self, cache: CacheClient = None, payment: PaymentClient = None):
        self._cache = cache or CacheClient()
        self._db_pool = get_pool()
        self._payment = payment or PaymentClient()

    def create_booking(
        self, user_id: str, destination: str, price: float, payment_token: str
    ) -> Optional[Booking]:
        """Create a booking and charge the user."""
        booking_id = str(uuid.uuid4())
        logger.info("Creating booking %s for user %s", booking_id, user_id)

        # Charge via payment gateway (allowed: booking → external_payment)
        charge_ok = self._payment.charge(payment_token, price)
        if not charge_ok:
            logger.warning("Payment failed for booking %s", booking_id)
            return None

        booking = Booking(
            booking_id=booking_id,
            user_id=user_id,
            destination=destination,
            price=price,
        )
        booking.status = "confirmed"

        # Cache the booking for quick lookup
        self._cache.set(f"booking:{booking_id}", booking_id)
        return booking

    def get_booking(self, booking_id: str) -> Optional[str]:
        """Look up a booking by ID."""
        return self._cache.get(f"booking:{booking_id}")
