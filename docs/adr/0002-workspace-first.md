# 0002 — Workspace-First Data Model

**Decision:** All resources belong to a workspace, not directly to a user.
**Why:** Supports teams and agencies without schema migration later.
**Alternatives considered:** User-owned resources directly.
**Consequences:** Scales to Agency tier without restructuring the database.