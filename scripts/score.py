"""score.py - weighted comparison of products from your own trial results."""
WEIGHTS = {"discovery": 2, "issuance": 1, "deployment": 4, "failure": 3,
           "keys": 2, "access": 2, "exit": 1}

def score(results):
    """results: {area: 0..5}. Missing areas score zero."""
    total = sum(WEIGHTS[a] * results.get(a, 0) for a in WEIGHTS)
    return round(100 * total / (5 * sum(WEIGHTS.values())))
