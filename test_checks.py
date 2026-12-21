from checks import check_nulls, find_duplicates

def test_finds_null_account():
    rows = [
        {"txn_id": 1, "account_id": 101},
        {"txn_id": 3, "account_id": None},
    ]
    assert check_nulls(rows) == [3]

def test_no_nulls():
    rows = [{"txn_id": 1, "account_id": 101}]
    assert check_nulls(rows) == []

def test_finds_duplicates():
    assert find_duplicates([1, 2, 2, 3, 4, 4]) == [2, 4]

def test_no_duplicates():
    assert find_duplicates([1, 2, 3]) == []