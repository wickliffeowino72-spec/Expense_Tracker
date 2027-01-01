from services.exceptions import ExpenseNotFound

class ExpenseManager:

    def __init__(self, expenses=None):
        self.expenses = expenses if expenses is not None else []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def display_expenses(self):
        if  not self.expenses:
            print("\nNo expenses recorded.")
            return
        print("\n" + "=" * 120 )
        print(" " * 27 + "EXPENSE RECORDS")
        print("=" * 120)

        print( 
            f"{'No.':<5}"
            f"{'Amount':<15}"
            f"{'Category':<18}"
            f"{'Description':<25}"
            f"{'Date': <15}"

        )

        print("-" * 120)

        for number, expense in enumerate(self.expenses, start=1):
            print(
                f"{number:<5}. "
                f"Amount:{expense.amount:<15.2f}"
                f"Category:{expense.category:<18}"
                f"Descripition:{expense.description:<25}"
                f"Date:{ expense.date:<15}" 
                
                )
            print("=" * 120)
            print(f"Total Records :{len(self.expenses)}")
            print(f"Total Expenditure:{self.calculate_total():,.2f}")
            print("=" * 120)
            
    def calculate_total(self):
        total = 0

        for expense in self.expenses:
            total += expense.amount

        return total     

    def calculate_by_category(self):
        spending = {}

        for expense in self.expenses:
            if expense.category in spending:
                spending[expense.category] += expense.amount
            else:
                spending[expense.category] = expense.amount
        return spending    

    def filter_by_category (self, category):
        results =[]

        for expense in self.expenses:
            if expense.category == category:
                results.append(expense)

        return results 
           
    def remove_expense(self, index):
       
       if 0 <= index < len(self.expenses):
           return self.expenses.pop(index)

       raise ExpenseNotFound (
           f"No expense found at the postion {index + 1}."
       )

       
    def filter_by_date(self,target_date):
        results =[]

        for expense in self.expenses:
            if expense.date == target_date:
                results.append(expense)

        return results

    def calculate_monthly_total(self, year, month):
        total = 0

        for expense in self.expenses:
           expense_year, expense_month, _ = map(
            int, expense.date.split("-")
           )

           if expense_year == year and expense_month == month:
            total += expense.amount

        return total

    def filter_by_amount_range(self, minimum, maximum):

        results = []

        for expense in self.expenses:
          
          if minimum <= expense.amount <= maximum:
            results.append(expense)

        return results
           
         