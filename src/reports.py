# src/reports.py

def categorize_expenses(expenses: list) -> dict:
    """Groups and sums expenses by category."""
    category_totals = {}
    for expense in expenses:
        category = expense.category
        category_totals[category] = category_totals.get(category, 0) + expense.amount
    return category_totals

def calculate_total(expenses: list) -> float:
    """Calculates the total amount of all expenses."""
    return sum(e.amount for e in expenses)

def generate_summary_report(expenses: list):
    """Generates a comprehensive summary report."""
    if not expenses:
        return "\n*** No expenses recorded to generate a report. ***\n"
    
    total = calculate_total(expenses)
    average = total / len(expenses)
    category_data = categorize_expenses(expenses)
    
    report = "\n📊 **FINANCIAL SUMMARY REPORT** 📊\n"
    report += "=" * 35 + "\n"
    report += f"| Total Expenses Spent: **\${total:,.2f}**\n"
    report += f"| Average Expense Value: \${average:,.2f}\n"
    report += f"| Total Transactions: {len(expenses)}\n"
    report += "=" * 35 + "\n"
    report += "**Category-wise Breakdown:**\n"
    
    # Sort categories by amount (descending)
    sorted_categories = sorted(category_data.items(), key=lambda item: item[1], reverse=True)

    for category, amount in sorted_categories:
        percentage = (amount / total) * 100
        report += f"| - {category:<15}: \${amount:,.2f} ({percentage:.1f}%)\n"
        
    report += "=" * 35 + "\n"
    
    # Optionally, save this report to the 'reports/' directory (not implemented here)
    
    return report