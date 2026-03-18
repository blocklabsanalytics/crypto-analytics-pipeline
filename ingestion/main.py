from extract import fetch_klines
from load import load_to_postgres, setup_and_clear_table
import time

def main():
    symbols = ['BTCUSDT', 'ETHUSDT', 'SOLUSDT']
    
    # Setup schema and truncate existing table to ensure a fresh run without appending dupes
    setup_and_clear_table()
    
    for symbol in symbols:
        print(f"Fetching data for {symbol}...")
        df = fetch_klines(symbol=symbol, interval='1d', limit=1000)
        
        # Add a symbol column before loading
        df['symbol'] = symbol
        
        load_to_postgres(df, table_name='binance_klines_raw')
        
        # Small sleep to respect rate limits
        time.sleep(1)
        
    print("Data ingestion pipeline completed successfully.")

if __name__ == "__main__":
    main()
