from api_handler import APIHandler
from converter import CurrencyConverter
from exceptions import APIError, InvalidCurrencyError

API_KEY = "0df09123565785ea8ea0ac50"  # put your free exchangerate-api key

def main():
    api = APIHandler(API_KEY)

    print("Fetching live exchange rates...")

    try:
        rates = api.fetch_rates("USD")
        print("Rates loaded from API.")
    except APIError as e:
        print("API Failed:", e)
        print("Loading cached rates...")
        rates = api.load_cached_rates()

    converter = CurrencyConverter(rates)
    print("Available currencies:", list(rates.keys()))

    print("\n=== Currency Converter Tool ===")
    while True:
        try:
            amount = float(input("\nEnter amount: "))
            from_curr = input("From Currency (e.g., USD): ").upper()
            to_curr = input("To Currency (e.g., INR): ").upper()

            result = converter.convert(amount, from_curr, to_curr)
            print(f"\n {amount} {from_curr} = {result} {to_curr}")

        except InvalidCurrencyError as e:
            print("Error:", e)
        except ValueError as e:
            print("Error:", e)
        except Exception as e:
            print("Unexpected error:", e)

        again = input("\nConvert again? (y/n): ").lower()
        if again != "y":
            break

if __name__ == "__main__":
    main()
