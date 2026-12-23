"""workload.py - renewals and staff hours per year at each lifetime limit."""
LIFETIMES = [398, 200, 100, 47]

def renewals_per_year(lifetime, fraction=2 / 3):
    return 365 / (lifetime * fraction)

def hours_per_year(certificates, hours_each, lifetime):
    return certificates * renewals_per_year(lifetime) * hours_each

if __name__ == "__main__":
    import sys
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    each = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    print(f"{count} certificates, {each} hours per manual renewal")
    for life in LIFETIMES:
        print(f"{life:>4} days: {renewals_per_year(life):5.1f} per year, "
              f"{hours_per_year(count, each, life):7.0f} hours")
