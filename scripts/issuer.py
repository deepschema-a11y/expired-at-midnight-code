"""issuer.py - the decision and deploy loop of a small central certificate issuer."""
from dataclasses import dataclass
from datetime import datetime, timezone

@dataclass
class Target:
    name: str
    not_before: datetime
    not_after: datetime
    fingerprint: str

def due(target, now, fraction=2 / 3):
    life = target.not_after - target.not_before
    return now >= target.not_before + life * fraction

def run(targets, issue, deploy, served, log, now=None):
    now = now or datetime.now(timezone.utc)
    failed = []
    for t in targets:
        if not due(t, now):
            continue
        try:
            new = issue(t.name)
            deploy(t.name, new)
            if served(t.name) != new.fingerprint:
                raise RuntimeError("served certificate unchanged")
            log(f"{t.name}: renewed")
        except Exception as e:
            failed.append(t.name)
            log(f"{t.name}: FAILED {e}")
    return failed
