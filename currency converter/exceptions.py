class APIError(Exception):
    """Raised when the API request fails."""
    pass


class InvalidCurrencyError(Exception):
    """Raised when an unsupported currency is used."""
    pass
