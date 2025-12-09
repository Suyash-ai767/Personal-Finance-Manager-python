# main.py
import sys
import os

# --- CRUCIAL CHANGE: ADD 'src' TO PYTHON PATH ---
# This allows the script to find modules inside the 'src' directory
# when executing 'python main.py' from the project root.
current_dir = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(current_dir, 'src')
if src_path not in sys.path:
    sys.path.append(src_path)
# ---------------------------------------------------

# Use simple, direct imports now that 'src' is in the path
from expense import Expense
from file_manager import FileManager
from utils import get_validated_amount, get_validated_date, get_input
import menu
from reports import generate_summary_report

class FinanceManagerApp:
    
    def __init__(self):
        # Instantiate the File Manager and load existing data
        self.file_manager = FileManager()
        self.expenses = self.file_manager.load_expenses()
        print(f"--- Application Ready. Loaded {len(self.expenses)} previous expenses. ---")

    def add_expense(self):
        """Collects input, validates, creates an Expense object, and saves."""
        print("\n--- Add New Expense ---")
        
        # 1. Get validated input from utils
        amount = get_validated_amount()
        category = get_input("Enter category (e.g., Food, Transport): ", required=True)
        date = get_validated_date()
        description = get_input("Enter description (optional): ", required=False)

        # 2. Create the Expense object
        new_expense = Expense(amount, category, date, description)
        self.expenses.append(new_expense)
        
        # 3. Save immediately for data persistence
        if self.file_manager.save_expenses(self.expenses):
            print("✅ Expense added and data saved successfully!")

    def run(self):
        """Main application loop."""
        while True:
            choice = menu.display_main_menu()

            if choice == '1':
                self.add_expense()
            elif choice == '2':
                # Use menu module to display the expense list
                menu.display_expenses(self.expenses)
            elif choice == '3':
                # Use reports module to generate and print the summary
                print(generate_summary_report(self.expenses))
            elif choice == '4':
                # Use file_manager for backup
                self.file_manager.backup_data()
            elif choice == '5':
                print("\nGoodbye! 👋 Thank you for managing your finances.")
                break
            else:
                print("\n❌ Invalid choice. Please select a number from 1 to 5.")

if __name__ == "__main__":
    try:
        app = FinanceManagerApp()
        app.run()
    except Exception as e:
        print(f"\n--- FATAL APPLICATION ERROR ---\n{e}")
        print("The application has shut down unexpectedly.")