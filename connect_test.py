import os
import snowflake.connector

conn = snowflake.connector.connect(
    account=os.environ["SNOW_ACCOUNT"],
    user=os.environ["SNOW_USER"],
    password=os.environ["SNOW_PASSWORD"],
    warehouse="PRACTICE_WH",
    database="BANK_DB",
    schema="RAW",
)

cur = conn.cursor()
cur.execute("SELECT COUNT(*) FROM transactions")
print("Row count:", cur.fetchone()[0])

cur.close()
conn.close()