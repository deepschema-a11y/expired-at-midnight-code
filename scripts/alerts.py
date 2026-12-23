"""alerts.py - grades served certificates by the share of lifetime remaining."""
from datetime import datetime, timezone

LEVELS = [(0.0, "expired"), (0.10, "page"), (0.20, "urgent"), (0.30, "ticket")]

def grade(not_before, not_after, now=None):
    now = now or datetime.now(timezone.utc)
    left = (not_after - now) / (not_after - not_before)
    for limit, label in LEVELS:
        if left <= limit:
            return label
    return "ok"
