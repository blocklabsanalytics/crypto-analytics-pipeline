#!/bin/bash
set -e

# Ensure containers are running
echo "Starting Docker containers..."
sudo docker compose up -d

# Activate virtual environment
echo "Activating Python virtual environment..."
source .venv/bin/activate

# 1. Run Data Ingestion
echo ""
echo "==== Running Python Data Ingestion array from Binance API ===="
PYTHONPATH=. python ingestion/main.py

# 2. Run Data Transformation
echo ""
echo "==== Running dbt transformations and tests ===="
cd dbt_crypto
DBT_PROFILES_DIR=. dbt run
DBT_PROFILES_DIR=. dbt test
cd ..

echo ""
echo "🎉 Pipeline executed successfully!"
echo "You can view the Grafana Dashboards at http://localhost:3000"
echo "Login credentials: admin / admin"
