# src/utils.py
import datetime

def get_validated_amount():
    """Prompts for and validates the expense amount."""
    while True:
        try:
            amount_str = input("Enter amount (e.g., 50.50): $").strip()
            amount = float(amount_str)
            if amount <= 0:
                raise ValueError("Amount must be a positive number.")
            return amount
        except ValueError as e:
            print(f"❌ **Invalid Input**: {e}. Please try again.")

def get_validated_date():
    """Prompts for and validates the expense date (YYYY-MM-DD)."""
    while True:
        date_str = input("Enter date (YYYY-MM-DD, leave blank for today): ").strip()
        if not date_str:
            return datetime.date.today().strftime("%Y-%m-%d")
        try:
            # Attempt to parse the date string using the required format
            datetime.datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("❌ **Invalid Date Format**: Use YYYY-MM-DD. Please try again.")

def get_input(prompt: str, required: bool = True) -> str:
    """Generic function for getting string input with optional requirement."""
    while True:
        value = input(prompt).strip()
        if required and not value:
            print("⚠️ **Input Required**: This field cannot be empty.")
        else:
            return value