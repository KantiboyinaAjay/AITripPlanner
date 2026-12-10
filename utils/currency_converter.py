import requests

class CurrencyConverter:
    def __init__(self, api_key: str):
        self.base_url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest"

    def convert_currency(self, from_currency: str, to_currency: str, amount: float) -> float:
        """
        Convert an amount from one currency to another.
        """
        try:
            url = f"{self.base_url}/{from_currency}"
            response = requests.get(url)
            print(response)
            if response.status_code != 200:
                raise Exception(f"Error fetching currency rates: {response.status_code}")
            rates = response.json().get("conversion_rates", {})
            if to_currency not in rates:
                raise Exception(f"Currency {to_currency} not found in exchange rates.")
            return amount * rates[to_currency]
        except Exception as e:
            raise e