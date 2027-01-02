import json
import math
import logging
from models.expense import Expense
from services.expense_manager import ExpenseManager
from services.storage import save_expenses, load_expenses, restore_expenses 
from reports.expense_report import generate_expense_report
from reports.expense_report import export_expenses_to_csv
from datetime import datetime

from services.exceptions import (
    InvalidExpenseAmount,
    ExpenseNotFound
)
logging.basicConfig(
    filename="expense_tracker.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def show_message(message, message_type="INFO"):
    print("\n" + "-" * 50)
    print(f"[{message_type}] {message}")    
    print("-" * 50)

def show_dashboard(manager):
    print("\n         FINANCIAL OVERVIEW")
    print("-" * 45)
    print(f"  Total Expense Records: {len(manager.expenses)}")
    print(f"  Total Expenditure:     {manager.calculate_total():,.2f}")
    print(f"  Spending Categories:   {len(manager.calculate_by_category())}")
    print("-" * 45)


def display_menu():
    print("\n" + "=" * 45)
    print("           PERSONAL EXPENSE TRACKER")
    print("=" * 45)

    print("\n         EXPENSE MANAGEMENT")
    print("-" * 45)
    print("  1.  Add Expense")
    print("  2.  View All Expenses")
    print("  3.  Calculate Total Expenditure")
    print("  4.  Spending by Category")
    print("  5.  Search by Category")
    print("  6.  Delete Expense")

    print("\n         DATE & FINANCIAL ANALYSIS")
    print("-" * 45)
    print("  7.  Search Expenses by Date")
    print("  8.  Calculate Monthly Expenditure")
    print("  12. Search by Amount Range")

    print("\n         REPORTS & DATA MANAGEMENT")
    print("-" * 45)
    print("  9.  Generate Expense Report")
    print("  10. Export Expenses to CSV")
    print("  11. Restore Expenses from Backup")
    

    print("\n  13. Exit")
    print("=" * 45)


def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if not math.isfinite(amount):
                show_message("Amount must be a finite number.", "ERROR")
                continue

            if amount <= 0:
                show_message("Amount must be greater than zero.", "ERROR")
                continue

            return amount

        except ValueError:
            show_message("Please enter a valid number.", "ERROR")

def get_valid_text(prompt, field_name, title_case=False):
    while True:
        value = input(prompt).strip()

        if not value:
            show_message(f"{field_name} cannot be empty.", "ERROR")
            continue

        if title_case:
            value = value.title()

        return value

def get_valid_date():
    while True:
        target_date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(target_date, "%Y-%m-%d")
            return target_date

        except ValueError:
            show_message(
                "Invalid date. Use YYYY-MM-DD.",
                "ERROR"
            )   

def get_valid_year_month():
    while True:
        try:
            year = int(input("Enter year (YYYY): "))
            month = int(input("Enter month (1-12): "))

            if year < 1:
                show_message("Year must be greater than zero.", "ERROR")
                continue

            if month < 1 or month > 12:
                show_message("Month must be between 1 and 12.", "ERROR")
                continue

            return year, month

        except ValueError:
            show_message("Enter valid whole numbers.", "ERROR")

def get_valid_expense_number(manager):
    while True:
        try:
            number = int(input("Enter expense number to delete: "))

            if number < 1 or number > len(manager.expenses):
                show_message(
                    "Invalid expense number. Try again.",
                    "ERROR"
                )
                continue

            return number - 1

        except ValueError:
            show_message(
                "Please enter a valid whole number.",
                "ERROR"
            )  

def confirm_action(message):
    while True:
        response = input(f"{message} (yes/no): ").strip().lower()

        if response == "yes":
            return True

        elif response == "no":
            return False

        else:
            show_message(
                "Invalid response. Please enter yes or no.",
                "ERROR"
            )
                          

def display_search_results(results, heading):
    if not results:
        show_message("No matching expenses found.", "WARNING")
        return

    print("\n" + "=" * 75)
    print(f" {heading}")
    print("=" * 75)

    for number, expense in enumerate(results, start=1):
        print(f"\nExpense {number}")
        print(f"Amount:      {expense.amount:,.2f}")
        print(f"Category:    {expense.category}")
        print(f"Description: {expense.description}")
        print(f"Date:        {expense.date}")

    print("\n" + "=" * 75)
    print(f"Matching Records: {len(results)}")
    print("=" * 75)

def main():

    try:
        manager = ExpenseManager(load_expenses())
        logging.info("Expense Tracker started sucessfully")

    except json.JSONDecodeError:
        logging.critical(
            f"Expense Tracker could not start: {error}"
        )

        print("Unable to start Expense Tracker.")
        print("Your expenses file is corrupted.")
        print("Please repair or restore your expense records.")
        
        raise SystemExit(1)

    
    while True:

        show_dashboard(manager)
        display_menu()

        choice = input("\nEnter your choice: ").strip()


        if choice == "1":

            amount = get_valid_amount()

            category = get_valid_text(
                "Enter category: ",
                "Category",
                title_case=True

            )
            description = get_valid_text(
                "Enter description: ",
                "Description"
            )

            try:
                expense = Expense(amount, category, description)

            except InvalidExpenseAmount as error:
                show_message(str(error), "ERROR")
                continue    


            manager.add_expense (expense)
            if save_expenses(manager.expenses):
               logging.info(
                   
                 f"Expense added: {expense.amount} | "  
                 f"{expense.category} | {expense.description}"

               )
               show_message("Expense added successfully!", "SUCCESS")

            else:
                manager.remove_expense(len(manager.expenses) - 1)

                show_message(
                    "Expense could not be saved. Please try again.",
                    "ERROR"
                )   


        elif choice == "2":

            manager.display_expenses()

        # Calculate Total
        elif choice == "3":

            total = manager.calculate_total()
            print("Total expenditure:", total)

        # Spending by Category
        elif choice == "4":

            spending = manager.calculate_by_category()

            if spending:
                print("\n========SPENDING BY CATEGORY=========")

                for category ,amount in spending.items():
                    print(f"{category} : {amount}")

            else:
                print("No expenses recorded yet.")        


        
        elif choice == "5":
            category = get_valid_text(
                "Enter a category to search : ",
                "Category",
                title_case =True
            
            )
            results = manager.filter_by_category(category)

            display_search_results(
                results,
                f"EXPENSES IN CATEGORY: {category}"
            
            )
        

        
        elif choice == "6":

            if  not  manager.expenses:
                show_message(
                    "No expense available to delete.",
                    "WARNING"
                )

            else: 
                manager.display_expenses()

                index = get_valid_expense_number(manager)

                try: 
                    removed = manager.remove_expense(index)

                except ExpenseNotFound  as error:
                    show_message(str(error), "ERROR")
                    continue

                
                if save_expenses(manager.expenses):
                        logging.info(
                            f"Expense deleted: {removed.amount} | "
                            f"{removed.category} | {removed.description}"
                        )
                        
                        show_message(
                            f"Expense '{removed.description}' deleted successfully!", 
                            "SUCCESS"
                        )

                else :
                    manager.expenses.insert(index, removed)

                    show_message(
                        "Deletion failed. Original expense restored"
                        "ERROR"
                    )


        elif choice =="7":
            target_date = get_valid_date()

            results = manager.filter_by_date(target_date)

            display_search_results(
                results,
                f"EXPENSES FOR {target_date}"
            )
            

        elif choice == "8":

            year, month = get_valid_year_month()

            total = manager.calculate_monthly_total(year, month)

            print("\n" + "=" * 45)
            print(f"MONTHLY EXPENDITURE: {year}-{month:02d}")
            print("=" * 45)
            print(f"Total Expenditure: {total:,.2f}")
            print("=" * 45)
            
            

        elif choice == "9":

        
           generate_expense_report(manager)

        elif choice == "10":
            export_expenses_to_csv(manager)
                            
        elif choice == "11":

            confirmed = confirm_action(
                "Are you sure you want to restore your backup?"

            )

            if confirmed:

                if restore_expenses():
                    manager = ExpenseManager(load_expenses())

                else:
                    show_message(
                        "Backup restoration failed.Current records preserved."
                        "ERROR"
                    )

            else:
                show_message(
                    "Backup restoration cancelled.",
                    "WARNING"
                )

            

        elif choice == "12":

            while True:
                try:

                    minimum = float(input("Enter minimum amount: "))
                

                    if not math.isfinite(minimum) or minimum < 0:
                        show_message(
                           
                            "Enter a valid non-negative minimum amount."
                            "ERROR"
                        
                        )
                        continue

                    break

                except ValueError:
                    show_message("Enter a valid number.", "ERROR")

            while True:
                    try:
                        maximum = float(input("Enter a maximum amount: "))

                        if not math.isfinite(maximum) or maximum < 0:
                            show_message(
                                "Enter a valid  non-negative maximum amount:",
                                "ERROR"

                            )
                            continue 
                        if maximum < minimum:
                            show_message(
                                "Maximum amount cannot be less than minimum amount.",
                                "ERROR"

                            )
                            continue

                        break 
                    except ValueError:
                        show_message("Enter a valid number.","ERROR")    
                            

            results = manager.filter_by_amount_range(minimum, maximum)

            display_search_results(
                results,
                f"EXPENSES BETWEEN { minimum:,.2f} AND {maximum:,.2f}."
            )

        
        # Exit
        elif choice == "13":

            print("Thank you for using Expense Tracker!HAPPY HOLIDAY!")
            break

        else:
            show_message("Invalid choice. Please try again.", "ERROR")

if __name__ == "__main__":
    main()