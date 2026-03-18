import requests
import pandas as pd
from datetime import datetime

def fetch_klines(symbol='BTCUSDT', interval='1d', limit=1000):
    url = "https://api.binance.com/api/v3/klines"
    params = {
        "symbol": symbol,
        "interval": interval,
        "limit": limit
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    
    # Binance kline format
    columns = [
        "open_time", "open", "high", "low", "close", "volume",
        "close_time", "quote_asset_volume", "number_of_trades",
        "taker_buy_base_asset_volume", "taker_buy_quote_asset_volume", "ignore"
    ]
    
    df = pd.DataFrame(data, columns=columns)
    
    # Convert timestamps to datetime
    df['open_time'] = pd.to_datetime(df['open_time'], unit='ms')
    df['close_time'] = pd.to_datetime(df['close_time'], unit='ms')
    
    # Cast numerical columns to floats
    numeric_cols = ["open", "high", "low", "close", "volume", 
                    "quote_asset_volume", "taker_buy_base_asset_volume", 
                    "taker_buy_quote_asset_volume"]
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric)
    
    # We can drop 'ignore'
    df = df.drop(columns=['ignore'])
    
    # Add extraction timestamp
    df['extracted_at'] = pd.Timestamp.now()
    
    return df
