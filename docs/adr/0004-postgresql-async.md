# 0004 — PostgreSQL with Async SQLAlchemy

**Decision:** PostgreSQL via asyncpg + SQLAlchemy 2 async engine.
**Why:** Relational data fits our domain. Async required for FastAPI performance.
**Alternatives considered:** MongoDB, sync SQLAlchemy.
**Consequences:** Slightly steeper learning curve. Worth it for performance.