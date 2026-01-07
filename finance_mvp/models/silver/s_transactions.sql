select
    transaction_id,
    account_id,
    cast(transaction_date as date) as transaction_date,
    amount,
    currency,
    status
from {{ ref('b_transactions') }}
where status = 'COMPLETED'
