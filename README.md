# Crypto Market Analytics Pipeline

A production-ready ELT data pipeline for cryptocurrency markets using Binance API, PostgreSQL, dbt, Grafana, and Docker.

## Architecture

1. **Extraction**: Python script (`ingestion/main.py`) fetches data from the Binance API, implementing robust error handling and tenacity-based retries.
2. **Loading**: Raw candlestick data is loaded into PostgreSQL (`raw` schema).
3. **Transformation**: `dbt` transforms raw data into a `staging` layer and aggregates metrics in `marts` models (Daily Metrics, 7/30-Day Moving Averages).
4. **Visualization**: Pre-provisioned Grafana Dashboards directly query the analytics marts natively.

## Prerequisites
- Docker & Docker Compose
- Python 3.10+

## Setup & Execution
1. Clone the repository and navigate into it.
2. Initialize and compile the pipeline by running the automated script. It handles virtual environment activation, API ingestion, and dbt execution.
   ```bash
   ./run.sh
   ```

## Viewing the Dashboard
Grafana is orchestrated through Docker and is pre-provisioned via configuration files (`grafana/provisioning/`).
1. Access Grafana at [http://localhost:3000](http://localhost:3000)
2. Login with `admin` / `admin`
3. Navigate to **Dashboards -> Crypto Dashboards** and select **Crypto Market Analytics (Production)**.

## Tests
Unit tests use `pytest` to validate Python extraction logic natively without hitting the live Binance API.
```bash
source .venv/bin/activate
pytest tests/
```
