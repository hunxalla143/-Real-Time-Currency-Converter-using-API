import requests
import json
import os
from config import API_URL, CACHE_FILE


class CurrencyAPI:

    @staticmethod
    def fetch_rates(base_currency):

        try:
            url = API_URL.format(base_currency.upper())

            response = requests.get(url, timeout=10)

            data = response.json()

            if data["result"] != "success":
                raise Exception("Invalid API response")

            CurrencyAPI.save_cache(data)

            return data

        except Exception as e:

            print(f"\nAPI Error: {e}")

            if os.path.exists(CACHE_FILE):
                print("Using Offline Cache...")

                with open(CACHE_FILE, "r") as f:
                    return json.load(f)

            raise Exception("No internet and no cache available")

    @staticmethod
    def save_cache(data):

        with open(CACHE_FILE, "w") as f:
            json.dump(data, f, indent=4)