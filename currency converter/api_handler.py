import requests
import json
from exceptions import APIError

class APIHandler:
    """Handles live API calls and caching of rates."""

    def __init__(self, api_key, cache_file="rates_cache.json"):
        self.api_key = api_key
        self.cache_file = cache_file

    def fetch_rates(self, base_currency="USD"):
        url = f"https://v6.exchangerate-api.com/v6/{self.api_key}/latest/{base_currency}"

        try:
            response = requests.get(url, timeout=5)

            if response.status_code != 200:
                raise APIError("API returned non-200 status code")

            data = response.json()

            if data.get("result") != "success":
                raise APIError("API Error: " + str(data))

            # Save to cache
            with open(self.cache_file, "w") as f:
                json.dump(data, f, indent=4)

            return data["conversion_rates"]

        except requests.exceptions.RequestException:
            raise APIError("Network error: Could not fetch live rates")

    def load_cached_rates(self):
        """Load rates from cache file if API fails."""
        try:
            with open(self.cache_file, "r") as f:
                data = json.load(f)
                return data.get("conversion_rates", {})
        except:
            raise APIError("Cache file missing or corrupted")
