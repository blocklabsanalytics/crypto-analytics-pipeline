
  
    

  create  table "crypto_analytics"."analytics"."mart_crypto_moving_averages__dbt_tmp"
  
  
    as
  
  (
    

with daily_close as (
    select
        symbol,
        date_trunc('day', close_time) as trade_date,
        -- get the last close price of the day
        (array_agg(close_price order by close_time desc))[1] as close_price
    from "crypto_analytics"."analytics"."stg_binance__klines"
    group by 1, 2
)

select
    symbol,
    trade_date,
    close_price,
    avg(close_price) over (
        partition by symbol 
        order by trade_date 
        rows between 6 preceding and current row
    ) as ma_7d,
    avg(close_price) over (
        partition by symbol 
        order by trade_date 
        rows between 29 preceding and current row
    ) as ma_30d
from daily_close
order by trade_date desc, symbol
  );
  