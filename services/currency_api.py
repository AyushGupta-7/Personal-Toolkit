import requests

class Currency:

    def get_base_currency(self, base_currency):
        url = "https://open.er-api.com/v6/latest"

        response = requests.get(f"{url}/{base_currency}", timeout=10)
        response.raise_for_status()

        data = response.json()

        return data

    def convert_currency(self, amount, exchange_rate):
        return amount * exchange_rate

    def display_result(self, base_currency, target_currency, amount, rate, converted_amount):
        print("\n========== CURRENCY CONVERSION ==========")

        print(f"Base Currency: {(base_currency)}")
        print(f"Target Currency: {target_currency}")
        print(f"Amount: {amount}")
        print(f"Exchange Rate: {rate}")
        print(f"Converted Amount: {converted_amount:.2f} {target_currency}")