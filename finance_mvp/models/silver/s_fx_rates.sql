select
    cast(date as date) as date,
    currency,
    usd_rate
from {{ ref('b_fx_rates') }}
