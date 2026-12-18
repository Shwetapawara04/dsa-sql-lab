# dsa-sql-lab

Python DSA modules with `pytest` unit tests and MySQL schema validation, automated via GitHub Actions on pull requests to `main`.

## Structure
- `src/stack.py` — Stack implementation
- `tests/test_stack.py` — Unit tests for `Stack`
- `sql/schema.sql` — MySQL DDL schema
- `sql/seed.sql` — Sample seed data
- `.github/workflows/ci.yml` — CI workflow (`python-tests` and `mysql-schema-check`)

## Run Tests Locally
```bash
py -m pytest -q
