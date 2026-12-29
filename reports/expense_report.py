import csv
from datetime import datetime

timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")

def generate_expense_report(manager):


    expenses = manager.expenses

    if not expenses:
        print("No expenses available to generate a report.")
        return
    

    total = manager.calculate_total()
    spending = manager.calculate_by_category()

    highest = max(expenses, key=lambda expense: expense.amount)
    lowest = min(expenses, key=lambda expense: expense.amount)

    report = []

    report.append("================================")
    report.append("       EXPENSE SUMMARY REPORT")
    report.append("================================")

    report.append(f"Total Expenses: {len(expenses)}")
    report.append(f"Total Expenditure: {total}")
    report.append(f"Highest Expense: {highest.amount} ({highest.category})")
    report.append(f"Lowest Expense: {lowest.amount} ({lowest.category})")

    report.append("\nSPENDING BY CATEGORY")

    for category, amount in spending.items():
        report.append(f"{category}: {amount}")

    report.append("\n================================")

    report_text = "\n".join(report)

    print(report_text)

    with open("reports/expense_report.txt", "w") as file:
        file.write(report_text)

    print("\nReport saved successfully!")

def export_expenses_to_csv(manager):

    if not manager.expenses:
        print("No expenses available to export.")
        return

    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")

    filename = f"reports/expenses_{timestamp}.csv"


    with open(filename, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Amount", "Category", "Description", "Date"])

        for expense in manager.expenses:
            writer.writerow([
                expense.amount,
                expense.category,
                expense.description,
                expense.date
            ])

    print("Expenses exported successfully!")    
