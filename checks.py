from collections import Counter

def check_nulls(rows):
    return [r["txn_id"] for r in rows if r["account_id"] is None]

def find_duplicates(ids):
    counts = Counter(ids)
    return [i for i, c in counts.items() if c > 1]