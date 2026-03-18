from sqlalchemy import create_engine, text
import pandas as pd

DB_URL = "postgresql://crypto_user:crypto_password@localhost:5432/crypto_analytics"

def setup_and_clear_table(schema: str = 'raw', table_name: str = 'binance_klines_raw'):
    engine = create_engine(DB_URL)
    with engine.begin() as conn:
        conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema}"))
        # Attempt to truncate the table if it already exists to avoid duplicates
        try:
            conn.execute(text(f"TRUNCATE TABLE {schema}.{table_name}"))
        except:
            pass

def load_to_postgres(df: pd.DataFrame, table_name: str = 'binance_klines_raw', schema: str = 'raw'):
    engine = create_engine(DB_URL)
    # Use append instead of replace to prevent PostgreSQL from dropping the table (which fails if views depend on it)
    df.to_sql(
        table_name, 
        engine, 
        schema=schema, 
        if_exists='append', 
        index=False
    )
    print(f"Loaded {len(df)} rows into {schema}.{table_name}")
