"""first_short.py - when each certificate will first be reissued under a new limit."""
from datetime import date, timedelta

LIMITS = [(date(2029, 3, 15), 47), (date(2027, 3, 15), 100), (date(2026, 3, 15), 200)]

def limit_on(issue_day):
    for start, days in LIMITS:
        if issue_day >= start:
            return days
    return 398

def next_issue(not_before, not_after, fraction=2 / 3):
    renew = not_before + timedelta(days=int((not_after - not_before).days * fraction))
    return renew, limit_on(renew)

if __name__ == "__main__":
    print(next_issue(date(2027, 1, 10), date(2027, 7, 29)))
