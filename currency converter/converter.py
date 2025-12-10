from exceptions import InvalidCurrencyError
from logger import Logger

class CurrencyConverter:
    """Main currency converter logic using OOP."""

    def __init__(self, rates):
        self.rates = rates
        self.logger = Logger()

    def convert(self, amount, from_currency, to_currency):
        from_currency = from_currency.upper().strip()
        to_currency = to_currency.upper().strip()

        try:
            amount = float(amount)
        except:
            raise ValueError("Amount must be numeric.")

        if from_currency not in self.rates:
            raise ValueError(f"Invalid FROM currency: {from_currency}")

        if to_currency not in self.rates:
            raise ValueError(f"Invalid TO currency: {to_currency}")

        usd_amount = amount / self.rates[from_currency]
        result = usd_amount * self.rates[to_currency]

        return round(result, 2)
