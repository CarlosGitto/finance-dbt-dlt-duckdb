SELECT *
FROM {{ source('finance', 'transactions') }}
