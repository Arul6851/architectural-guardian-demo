"""
API Gateway endpoints for TravelBooker.
✅ CLEAN — Presentation Layer correctly routes through Business Logic only.
"""

import json
import logging

# ✅ Allowed: api_gateway --> auth_service
from src.services.auth.service import AuthService

# ✅ Allowed: api_gateway --> booking_service
from src.services.booking.service import BookingService

# ✅ Allowed: api_gateway --> search_service
from src.services.search.service import SearchService

logger = logging.getLogger(__name__)

_auth = AuthService()
_booking = BookingService()
_search = SearchService()


def handle_login(body: dict) -> dict:
    """POST /login — authenticate and return session token."""
    email = body.get("email", "")
    password = body.get("password", "")
    token = _auth.authenticate(email, password)
    if token:
        return {"status": 200, "token": token}
    return {"status": 401, "error": "Invalid credentials"}


def handle_search(query: dict) -> dict:
    """GET /search — search for available trips."""
    origin = query.get("origin", "")
    destination = query.get("destination", "")
    date = query.get("date", "")
    results = _search.search(origin, destination, date)
    return {
        "status": 200,
        "results": [
            {"destination": r.destination, "price": r.price, "seats": r.seats}
            for r in results
        ],
    }


def handle_book(token: str, body: dict) -> dict:
    """POST /book — create a booking (requires valid session token)."""
    user_email = _auth.verify_token(token)
    if not user_email:
        return {"status": 401, "error": "Unauthorized"}

    booking = _booking.create_booking(
        user_id=user_email,
        destination=body.get("destination", ""),
        price=body.get("price", 0.0),
        payment_token=body.get("payment_token", ""),
    )
    if booking:
        return {"status": 201, "booking_id": booking.booking_id}
    return {"status": 402, "error": "Payment failed"}
