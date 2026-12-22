# Snowflake + dbt + Pytest: ETL Data Validation (Practice Project)

A personal practice project to learn cloud ETL testing. Uses dummy banking
data only.

## What it covers
- Snowflake: staging files, COPY INTO, rejected-row handling, Time Travel
- dbt: sources, staging and mart models, seeds, snapshots, incremental models
- dbt tests: unique, not_null, relationships, accepted_values, custom tests
- Python: Pytest suite with a shared Snowflake fixture, pandas row-level reconciliation
- Puthon test for validating tgt_student table

## Defects the tests catch
| Defect | Detected by |
|---|---|
| Row rejected at load (bad amount) | Source vs target comparison |
| Null account_id | not_null test |
| Duplicate txn_id | Duplicate check |
| Value mismatch between source and target | pandas comparison |
| Late-arriving record skipped by incremental model | Incremental load test |

## Running the tests
1. `python -m venv venv` then `venv\Scripts\activate`
2. `python -m pip install snowflake-connector-python pandas pytest`
3. Set `SNOW_ACCOUNT`, `SNOW_USER` and `SNOW_PASSWORD` as environment variables
4. `python -m pytest -v`

Credentials are read from environment variables and are never stored in the code.