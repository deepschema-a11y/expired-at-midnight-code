"""site_risk.py - flags sites whose link outages could outlast the renewal margin."""

def margin_days(lifetime, renew_fraction):
    return lifetime * (1 - renew_fraction)

def at_risk(sites, lifetime=47, renew_fraction=2 / 3, safety=2):
    limit = margin_days(lifetime, renew_fraction)
    return sorted(name for name, worst_outage_days in sites.items()
                  if worst_outage_days * safety > limit)

if __name__ == "__main__":
    print(at_risk({"north depot": 2, "island office": 12, "plant 3": 9}))
