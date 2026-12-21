

def test_no_duplicate_txn_ids(cur):
    cur.execute("""
        SELECT txn_id FROM transactions
        GROUP BY txn_id HAVING COUNT(*) > 1
    """)
    assert cur.fetchall() == []

def test_source_target_counts_match(cur):
    cur.execute("SELECT COUNT(*) FROM src_transactions")
    src = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM transactions")
    tgt = cur.fetchone()[0]
    assert src == tgt, f"source={src}, target={tgt}"

def test_no_null_txn_id(cur):
    cur.execute("SELECT COUNT(*) FROM transactions WHERE txn_id IS NULL")
    assert cur.fetchone()[0] == 0

def test_no_missing_ids_in_target(cur):
    cur.execute("""
        SELECT txn_id FROM src_transactions
        MINUS
        SELECT txn_id FROM transactions
    """)
    assert cur.fetchall() == []

def test_amount_totals_match_for_matching_ids(cur):
    cur.execute("""
        SELECT s.txn_id, s.amount, t.amount
        FROM src_transactions s
        JOIN transactions t ON s.txn_id = t.txn_id
        WHERE s.amount <> t.amount
    """)
    assert cur.fetchall() == []