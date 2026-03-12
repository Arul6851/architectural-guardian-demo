# TravelBooker — Demo Project

> **This directory is the scaffold for the standalone `architectural-guardian-demo` GitLab repo.**
> Deploy it as its own repo and enable the Guardian flows — MRs on that repo will be reviewed
> by the Guardian, making the demo authentic and live.

This sample project demonstrates the **Architectural Guardian** in action.
It is a simplified travel booking API with intentional architectural violations
for demo purposes.

## Project Structure

```
src/
├── ui/                        # Presentation Layer
│   ├── dashboard.py           # ✅ Mostly clean (1 minor violation)
│   └── admin_panel.py         # 🔴 MAJOR violations (3 violations)
├── api/                       # Presentation Layer (API Gateway)
│   └── endpoints.py           # ✅ Clean
├── services/
│   ├── auth/                  # Business Logic Layer
│   │   └── service.py         # ✅ Clean
│   ├── booking/               # Business Logic Layer
│   │   └── service.py         # ✅ Clean
│   └── search/                # Business Logic Layer
│       ├── service.py         # ✅ Clean
│       └── bad_search.py      # 🟡 MINOR violation (1 violation)
├── database/                  # Data Layer
│   ├── models.py              # ✅ Clean
│   └── connection.py          # ✅ Clean
├── cache/                     # Data Layer
│   └── client.py              # ✅ Clean
└── external/
    └── payment/               # External Layer
        └── client.py          # ✅ Clean
```

## Intentional Violations (for demo)

### Scenario 1: MINOR — `src/ui/dashboard.py`

**Violation:** UI layer imports directly from the Database layer.

```python
# 🔴 VIOLATION: ui --> database (FORBIDDEN)
from src.database.connection import get_pool
```

**Expected Guardian response:**
- Detects 1 violation in 1 file → MINOR severity
- Posts comment with `🟡 MINOR` badge
- Includes GitLab suggestion block showing the fix
- Hints that `/guardian fix` will auto-commit the suggestion

**Fix:** Remove the direct DB import. The UI should call an API endpoint which
delegates to the appropriate service.

---

### Scenario 2: MAJOR — `src/ui/admin_panel.py`

**Violation:** UI layer imports directly from Database, Auth Service, AND Cache.

```python
# 🔴 VIOLATION 1: ui --> database
from src.database.models import User, Booking

# 🔴 VIOLATION 2: ui --> auth_service
from src.services.auth.service import AuthService

# 🔴 VIOLATION 3: ui --> cache
from src.cache.client import CacheClient
```

**Expected Guardian response:**
- Detects 3 violations in 1 file → MAJOR severity (3+ threshold)
- Posts comment with `🔴 MAJOR` badge and violation Mermaid diagram
- Remediator agent creates `guardian/remediate-{mr_iid}` branch
- Opens remediation MR with fixes and assigns tech lead as reviewer

---

### Scenario 3: MINOR — `src/services/search/bad_search.py`

**Violation:** Search service imports from External Payment gateway.

```python
# 🔴 VIOLATION: search_service --> external_payment (FORBIDDEN)
from src.external.payment.client import PaymentClient
```

**Expected Guardian response:**
- Detects 1 violation → MINOR severity
- Suggestion: remove payment logic from search (move to booking service)

---

## Running the Demo

### 1. Check the architecture against the demo project

```bash
# From the repo root
python -c "
from src.parsers.mermaid_parser import parse_architecture_file
from src.parsers.ast_analyzer import analyze_directory
from src.analyzers.violation_detector import ViolationDetector

graph = parse_architecture_file('demo/docs/ARCHITECTURE.md')
analyses = analyze_directory('demo/src')
report = ViolationDetector(graph).detect(analyses)
print(report.to_markdown_summary())
"
```

### 2. Generate the MR comment

```bash
python -c "
from src.parsers.mermaid_parser import parse_architecture_file
from src.parsers.ast_analyzer import analyze_directory
from src.analyzers.violation_detector import ViolationDetector
from src.reporters.mr_commenter import build_mr_comment

graph = parse_architecture_file('demo/docs/ARCHITECTURE.md')
analyses = analyze_directory('demo/src')
report = ViolationDetector(graph).detect(analyses)
print(build_mr_comment(report))
"
```

### 3. View the health report

```bash
python -c "
from src.parsers.mermaid_parser import parse_architecture_file
from src.parsers.ast_analyzer import analyze_directory
from src.analyzers.violation_detector import ViolationDetector
from src.reporters.health_scorer import HealthScorer

graph = parse_architecture_file('demo/docs/ARCHITECTURE.md')
analyses = analyze_directory('demo/src')
report = ViolationDetector(graph).detect(analyses)

file_comp_map = {
    fa.file_path: graph.get_component_for_path(fa.file_path)
    for fa in analyses
    if graph.get_component_for_path(fa.file_path)
}
health = HealthScorer().score(report, file_comp_map)
print(health.to_markdown())
"
```

## Architecture Diagram

The allowed dependency graph for this project:

```
Presentation Layer
  UI  ──────────────┐
  API Gateway ──────┼──► Auth Service ──► Database
                    ├──► Booking Service ──► Database
                    │                   ──► Cache
                    │                   ──► External Payment
                    └──► Search Service ──► Database
                                        ──► Cache
```

**Forbidden paths (what the Guardian blocks):**
- UI → Database ❌
- UI → Auth Service ❌
- UI → Cache ❌
- Search Service → External Payment ❌
- Database → anything ❌

## Deploying as a Standalone Repo

1. Create a new GitLab repo named `architectural-guardian-demo`
2. Copy the contents of this `demo/` directory to the new repo root
3. Copy `flows/` from the main Guardian repo into the demo repo
4. Copy `.gitlab/guardian/config.yml` into the demo repo
5. Enable the Guardian flows via **GitLab → Automate → Flows**
6. Raise any MR on the demo repo — the Guardian will review it live
