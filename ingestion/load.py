import os
from sqlalchemy import create_engine, text
import pandas as pd
from dotenv import load_dotenv
import logging

load_dotenv()
logger = logging.getLogger(__name__)

DB_USER = os.getenv("POSTGRES_USER", "crypto_user")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "crypto_password")
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")
DB_NAME = os.getenv("POSTGRES_DB", "crypto_analytics")

DB_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def setup_and_clear_table(schema: str = 'raw', table_name: str = 'binance_klines_raw'):
    engine = create_engine(DB_URL)
    with engine.begin() as conn:
        conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema}"))
        try:
            conn.execute(text(f"TRUNCATE TABLE {schema}.{table_name}"))
            logger.info(f"Truncated existing table {schema}.{table_name}")
        except Exception as e:
            logger.debug(f"Table truncation skipped or failed: {e}")

def load_to_postgres(df: pd.DataFrame, table_name: str = 'binance_klines_raw', schema: str = 'raw'):
    engine = create_engine(DB_URL)
    df.to_sql(
        table_name, 
        engine, 
        schema=schema, 
        if_exists='append', 
        index=False
    )
    logger.info(f"Loaded {len(df)} rows into {schema}.{table_name}")
