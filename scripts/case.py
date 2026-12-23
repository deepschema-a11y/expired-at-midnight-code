"""case.py - compares manual renewal cost with an automation project over years."""
def manual_cost(certs, hours_each, rate, lifetime):
    renewals = 365 / (lifetime * 2 / 3)
    return certs * renewals * hours_each * rate

def cumulative(certs=60, hours_each=2.0, rate=80, build_hours=300,
               run_hours_year=80, lifetimes=(200, 100, 100, 47)):
    manual, auto = [], []
    m = 0
    a = build_hours * rate
    for life in lifetimes:
        m += manual_cost(certs, hours_each, rate, life)
        a += run_hours_year * rate
        manual.append(round(m))
        auto.append(round(a))
    return manual, auto

if __name__ == "__main__":
    for year, (m, a) in enumerate(zip(*cumulative()), 1):
        print(f"year {year}: manual {m:>8,}   automated {a:>8,}")
