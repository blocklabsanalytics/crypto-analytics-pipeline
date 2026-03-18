
  create view "crypto_analytics"."analytics"."stg_binance__klines__dbt_tmp"
    
    
  as (
    

with raw_data as (
    select * from "crypto_analytics"."raw"."binance_klines_raw"
)

select
    symbol,
    open_time::timestamp as open_time,
    open::numeric as open_price,
    high::numeric as high_price,
    low::numeric as low_price,
    close::numeric as close_price,
    volume::numeric as volume,
    close_time::timestamp as close_time,
    quote_asset_volume::numeric as quote_volume,
    number_of_trades::int as trades_count,
    taker_buy_base_asset_volume::numeric as taker_buy_base_volume,
    taker_buy_quote_asset_volume::numeric as taker_buy_quote_volume,
    extracted_at::timestamp as extracted_at
from raw_data
  );