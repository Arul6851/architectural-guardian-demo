"""
Database models for TravelBooker.
✅ CLEAN — Data Layer has no imports from other components.
"""

import datetime


class User:
    """Represents an authenticated user."""
    def __init__(self, user_id: str, email: str, created_at: datetime.datetime = None):
        self.user_id = user_id
        self.email = email
        self.created_at = created_at or datetime.datetime.utcnow()


class Booking:
    """Represents a travel booking."""
    def __init__(self, booking_id: str, user_id: str, destination: str, price: float):
        self.booking_id = booking_id
        self.user_id = user_id
        self.destination = destination
        self.price = price
        self.status = "pending"


class SearchResult:
    """Represents a search result for available trips."""
    def __init__(self, destination: str, departure: str, price: float, seats: int):
        self.destination = destination
        self.departure = departure
        self.price = price
        self.seats = seats
