{{ config(materialized='table') }}

with staging as (
    select * from {{ ref('stg_binance__klines') }}
)

select
    symbol,
    date_trunc('day', open_time) as trade_date,
    min(open_price) as daily_low_open,
    max(high_price) as daily_high,
    min(low_price) as daily_low,
    sum(volume) as total_volume,
    sum(trades_count) as total_trades
from staging
group by 1, 2
order by 2 desc, 1
