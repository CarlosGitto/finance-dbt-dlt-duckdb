SELECT
    *
FROM {{ source('finance', 'fx_rates') }}