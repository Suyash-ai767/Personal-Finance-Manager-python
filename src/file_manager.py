# src/file_manager.py
import csv
import os
from datetime import datetime
from expense import Expense # Assuming direct import from a sibling module

DATA_FILE = 'data/expenses.csv'
FIELDNAMES = ['amount', 'category', 'date', 'description']

class FileManager:
    
    def __init__(self):
        # Ensure the 'data' directory exists
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        if not os.path.exists(DATA_FILE):
            self._write_header()

    def _write_header(self):
        """Writes the CSV header if the data file is newly created."""
        try:
            with open(DATA_FILE, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
                writer.writeheader()
        except IOError as e:
            print(f"⚠️ **File Error**: Could not write header to {DATA_FILE}. {e}")

    def load_expenses(self):
        """Loads all expenses from the CSV file."""
        expenses = []
        try:
            with open(DATA_FILE, 'r', newline='') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    try:
                        expenses.append(Expense.from_dict(row))
                    except (ValueError, KeyError) as e:
                        # Handles cases where CSV data is malformed (e.g., non-float amount)
                        print(f"⚠️ **Data Corruption Warning**: Skipping invalid row: {row}. Error: {e}")
            return expenses
        except FileNotFoundError:
            return []
        except Exception as e:
            print(f"❌ **Error occurred while loading data**: {e}")
            return []

    def save_expenses(self, expenses: list[Expense]):
        """Saves the current list of Expense objects to the CSV file."""
        try:
            with open(DATA_FILE, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
                writer.writeheader()
                for expense in expenses:
                    writer.writerow(expense.to_dict())
            return True
        except IOError as e:
            print(f"❌ **File Save Error**: Failed to save data. {e}")
            return False

    def backup_data(self):
        """Creates a timestamped backup of the data file."""
        if not os.path.exists(DATA_FILE):
            print("No data file to backup.")
            return

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = f"data/expenses_backup_{timestamp}.csv"
        
        try:
            with open(DATA_FILE, 'r') as src, open(backup_file, 'w') as dest:
                dest.write(src.read())
            print(f"\n✅ **Success**: Data backed up to {backup_file}")
        except Exception as e:
            print(f"❌ **Error**: Backup failed. {e}")