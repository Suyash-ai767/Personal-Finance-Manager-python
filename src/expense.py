# src/expense.py

class Expense:
    """Represents a single financial transaction."""
    
    def __init__(self, amount: float, category: str, date: str, description: str = ""):
        # Data is assumed validated before object creation
        self.amount = amount
        self.category = category.strip().capitalize()
        self.date = date.strip() # Format: YYYY-MM-DD
        self.description = description.strip()

    def to_dict(self):
        """Converts the expense object to a dictionary for CSV writing."""
        return {
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
            "description": self.description
        }

    @staticmethod
    def from_dict(data):
        """Creates an Expense object from a dictionary (for loading from CSV)."""
        # Ensure correct type casting from CSV strings
        return Expense(
            amount=float(data['amount']),
            category=data['category'],
            date=data['date'],
            description=data['description']
        )

    def __str__(self):
        """User-friendly string representation for display."""
        return f"[{self.date}] **{self.category}**: \${self.amount:,.2f} ({self.description})"