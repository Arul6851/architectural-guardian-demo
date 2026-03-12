# TravelBooker Architecture

> **Source of truth for architectural boundaries.**
> The Architectural Guardian enforces these rules on every Merge Request.

## Component Dependency Graph

```mermaid
graph TD
    subgraph "Presentation Layer"
        UI[ui]
        API[api_gateway]
    end

    subgraph "Business Logic Layer"
        AUTH[auth_service]
        BOOKING[booking_service]
        SEARCH[search_service]
    end

    subgraph "Data Layer"
        DB[database]
        CACHE[cache]
    end

    subgraph "External"
        EXT_PAYMENT[external_payment]
    end

    %% Allowed dependencies
    UI --> API
    API --> AUTH
    API --> BOOKING
    API --> SEARCH

    AUTH --> DB
    AUTH --> CACHE
    BOOKING --> DB
    BOOKING --> CACHE
    SEARCH --> DB
    SEARCH --> CACHE

    BOOKING --> EXT_PAYMENT

    %% FORBIDDEN (examples of what NOT to do):
    %% UI --> DB          (Presentation cannot touch Data layer directly)
    %% UI --> AUTH        (Must go through API Gateway)
    %% SEARCH --> EXT_PAYMENT  (Search has no payment business)
    %% DB --> anything    (Data layer has no outward dependencies)
```

## Module Mapping

| Component | Source Directory | Description |
|-----------|-----------------|-------------|
| `ui` | `src/ui/` | Frontend dashboard and views |
| `api_gateway` | `src/api/` | REST API endpoints |
| `auth_service` | `src/services/auth/` | Authentication & sessions |
| `booking_service` | `src/services/booking/` | Booking & transactions |
| `search_service` | `src/services/search/` | Search & availability |
| `database` | `src/database/` | ORM models & DB connections |
| `cache` | `src/cache/` | Redis caching layer |
| `external_payment` | `src/external/payment/` | Stripe integration |
