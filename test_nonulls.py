
def test_check_tgtnonull(cur):
    cur.execute("""
            SELECT * FROM bank_db.dbt_dev.stg_transactions where account_id is null
    """)
    assert cur.fetchall() == []
    
    