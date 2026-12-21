import pandas as pd

def load(cur, table):
    cur.execute(f"SELECT txn_id, account_id, amount, txn_date FROM {table} ORDER BY txn_id")
    cols = [c[0].lower() for c in cur.description]
    return pd.DataFrame(cur.fetchall(), columns=cols)

def test_full_row_match(cur):
    src = load(cur, "src_transactions").drop_duplicates()
    tgt = load(cur, "transactions").drop_duplicates()

    merged = src.merge(tgt, on="txn_id", how="outer",
                       suffixes=("_src", "_tgt"), indicator=True)

    missing = merged[merged["_merge"] == "left_only"]
    extra = merged[merged["_merge"] == "right_only"]
    both = merged[merged["_merge"] == "both"]
    changed = both[(both["amount_src"] != both["amount_tgt"]) |
                   (both["account_id_src"].fillna(-1) != both["account_id_tgt"].fillna(-1))]

    problems = []
    if len(missing): problems.append(f"missing in target: {missing['txn_id'].tolist()}")
    if len(extra): problems.append(f"extra in target: {extra['txn_id'].tolist()}")
    if len(changed): problems.append(f"value mismatch: {changed['txn_id'].tolist()}")

    assert not problems, " | ".join(problems)