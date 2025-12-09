# src/menu.py

def display_main_menu():
    """Displays the main menu options and returns the user's choice."""
    print("\n💰 Personal Finance Manager 💰")
    print("=" * 35)
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. Generate Summary Report")
    print("4. Backup Data")
    print("5. Exit")
    print("=" * 35)
    return input("Enter your choice (1-5): ").strip()

def display_expenses(expenses):
    """Prints a formatted list of all expenses."""
    if not expenses:
        print("\n*** No expenses recorded yet. ***")
        return

    print("\n--- All Recorded Expenses ---")
    # Sort by date for better readability (most recent first)
    sorted_expenses = sorted(expenses, key=lambda e: e.date, reverse=True)
    
    # Simple table header
    print(f"{'No.':<4} {'Date':<12} {'Amount':<10} {'Category':<15} Description")
    print("-" * 60)
    
    for i, expense in enumerate(sorted_expenses, 1):
        print(f"{i:<4} {expense.date:<12} ${expense.amount:<9.2f} {expense.category:<15} {expense.description}")
    print("-" * 60)