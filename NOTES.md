# Engineering log

What I tried, what failed, and why I chose what I chose. Newest entries at the top.

---

## 2026-12-10 — Phase 0: repo setup

- Created the repo skeleton, Python environment and CI (pytest on every push).
- `gnc` is an installable package (`pip install -e ".[dev]"`) so tests import it the same way locally and in CI.
