# 0001 — Modular Monolith Architecture

**Decision:** Use a modular monolith instead of microservices.
**Why:** Solo founder, MVP stage. Microservices add complexity with zero benefit at this scale.
**Alternatives considered:** Microservices, pure monolith.
**Consequences:** Easier to develop and debug now. Can extract modules into services later.