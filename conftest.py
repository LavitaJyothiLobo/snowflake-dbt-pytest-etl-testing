import os
import pytest
import snowflake.connector

@pytest.fixture(scope="session")
def cur():
    conn = snowflake.connector.connect(
        account=os.environ["SNOW_ACCOUNT"],
        user=os.environ["SNOW_USER"],
        password=os.environ["SNOW_PASSWORD"],
        warehouse="PRACTICE_WH",
        database="BANK_DB",
        schema="RAW",
    )
    cursor = conn.cursor()
    yield cursor
    cursor.close()
    conn.close()