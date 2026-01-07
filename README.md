# Finance MVP — dbt + dlt + DuckDB

Mini end-to-end data engineering project to practice **dbt**, **dlt**, and the **Medallion Architecture** using **DuckDB** as the storage layer.

## Architecture

- **Ingestion**: dlt (Python)
- **Storage**: DuckDB (file-based)
- **Transformations**: dbt
- **Architecture pattern**: Medallion (Bronze / Silver / Gold)


## Data Sources

- FX rates
- Financial transactions

## Models

### Bronze
- Raw ingestion from DuckDB
- Minimal transformations

### Silver
- Data cleaning
- Type casting
- Normalization

### Gold
- Business-level aggregation
- Daily USD transaction volume

## How to run

```bash
# 1. Run ingestion
python ingestion/dlt_pipeline.py

# 2. Run dbt models
dbt run

# 3. Run tests (optional)
dbt test

# 4. Explore docs
dbt docs generate
dbt docs serve
```

## Purpose

This project is intended as:

- Hands-on dbt practice

- Reference mini-pipeline

---
