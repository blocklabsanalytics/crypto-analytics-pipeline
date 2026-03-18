select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
    



select symbol
from "crypto_analytics"."analytics"."mart_crypto_moving_averages"
where symbol is null



      
    ) dbt_internal_test