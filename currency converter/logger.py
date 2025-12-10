import datetime

class Logger:
    """Handles logging of conversions."""
    
    def __init__(self, filename="logs.txt"):
        self.filename = filename

    def log(self, message):
        with open(self.filename, "a") as f:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{timestamp}] {message}\n")
