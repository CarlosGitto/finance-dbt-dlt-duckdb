select
    t.transaction_date,
    sum(
        case
            when t.currency = 'USD' then t.amount
            else t.amount * f.usd_rate
        end
    ) as total_volume_usd
from {{ ref('s_transactions') }} t
left join {{ ref('s_fx_rates') }} f
  on t.currency = f.currency
 and t.transaction_date = f.date
group by 1
