import pandas as pd
import pytest

SRC = "bank_db.raw.student"
TGT = "bank_db.dbt_dev.tgt_student"

def load(cur, table):
    cur.execute(f"select * from {table}")
    cols = [c[0].lower() for c in cur.description]
    return pd.DataFrame(cur.fetchall(), columns=cols)

def expected_target(src):
    """Apply the business rules to the source, the way the target should."""
    exp = src.copy()
    exp["postal_code"] = exp["address"].str.extract(r"(\d{6})", expand=False)
    exp["filename"] = exp["filename"].str.replace(r"[^A-Za-z]", "", regex=True)
    return exp[["st_name", "sub", "mark", "address", "postal_code", "filename"]]
def normalise(df):
    """Make nulls and types comparable: everything becomes trimmed text."""
    df = df.fillna("").astype(str)
    return df.apply(lambda col: col.str.strip()).drop_duplicates()


def diff(left, right):
    """Rows in left that are not in right (like SQL MINUS)."""
    m = left.merge(right, how="left", indicator=True)
    return m[m["_merge"] == "left_only"].drop(columns="_merge")


@pytest.fixture(scope="module")
def data(cur):
    src = load(cur, SRC)
    tgt = load(cur, TGT)
    return src, tgt


def test_count_matches(data):
    src, tgt = data
    assert len(src) == len(tgt), f"source={len(src)}, target={len(tgt)}"


def test_source_minus_target(data):
    src, tgt = data
    missing = diff(normalise(expected_target(src)), normalise(tgt))
    assert missing.empty, f"In source, not in target:\n{missing.to_string()}"


def test_target_minus_source(data):
    src, tgt = data
    extra = diff(normalise(tgt), normalise(expected_target(src)))
    assert extra.empty, f"In target, not in source:\n{extra.to_string()}"
