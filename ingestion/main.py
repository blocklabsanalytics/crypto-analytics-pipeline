import logging
from extract import fetch_klines
from load import load_to_postgres, setup_and_clear_table
import time

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

def main():
    setup_logging()
    logger = logging.getLogger(__name__)
    
    symbols = ['BTCUSDT', 'ETHUSDT', 'SOLUSDT']
    logger.info("Starting Data Ingestion Pipeline")
    
    logger.info("Initializing Database schema and truncating table")
    setup_and_clear_table()
    
    for symbol in symbols:
        try:
            df = fetch_klines(symbol=symbol, interval='1d', limit=1000)
            if not df.empty:
                df['symbol'] = symbol
                load_to_postgres(df, table_name='binance_klines_raw')
            else:
                logger.warning(f"Skipping empty dataframe for {symbol}")
            
            # Rate limiting
            time.sleep(1)
        except Exception as e:
            logger.error(f"Failed processing {symbol}: {e}")
            
    logger.info("Data Ingestion Pipeline completed.")

if __name__ == "__main__":
    main()
