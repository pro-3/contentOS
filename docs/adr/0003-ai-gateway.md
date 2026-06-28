# 0003 — AI Provider Abstraction

**Decision:** All agents call an internal AI Gateway, never AI providers directly.
**Why:** Switching providers should be one config change, not a codebase refactor.
**Alternatives considered:** Direct API calls in each agent.
**Consequences:** Small upfront cost. Massive flexibility long-term.