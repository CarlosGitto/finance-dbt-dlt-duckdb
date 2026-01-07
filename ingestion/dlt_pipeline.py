import dlt
import requests
import random
from datetime import date

@dlt.source
def finance_source():

    @dlt.resource(write_disposition="append")
    def fx_rates():
        data = requests.get(
            "https://api.frankfurter.app/latest?from=USD"
        ).json()

        for currency, rate in data["rates"].items():
            yield {
                "date": data["date"],
                "currency": currency,
                "usd_rate": 1 / rate
            }

    @dlt.resource(write_disposition="append")
    def transactions():
        for i in range(20):
            yield {
                "transaction_id": random.randint(1, 10_000),
                "account_id": random.randint(1, 5),
                "transaction_date": date.today().isoformat(),
                "amount": round(random.uniform(10, 500), 2),
                "currency": random.choice(["USD", "EUR"]),
                "status": "COMPLETED"
            }

    return fx_rates(), transactions()


pipeline = dlt.pipeline(
    pipeline_name="finance",
    destination="duckdb",
    dataset_name="bronze"
)

pipeline.run(finance_source())
