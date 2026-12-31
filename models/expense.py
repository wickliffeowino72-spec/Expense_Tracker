from datetime import date
from services.exceptions import InvalidExpenseAmount


class Expense:

    def __init__(self, amount, category, description, expense_date=None):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = expense_date if expense_date else date.today().isoformat()

    @property
    def amount(self):
        return self.__amount


    @amount.setter
    def amount(self, value):

        self.validate_amount(value)

        self.__amount = value


    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):

        cls.validate_amount(data["amount"])
        cls.validate_text(data["category"], "Category")
        cls.validate_text(data["description"], "Description")
        cls.validate_date(data["date"])

        return cls(
            amount=data["amount"],
            category=data["category"],
            description=data["description"],
            expense_date=data.get("date")
            
        )

    @staticmethod
    def validate_amount(amount):

        if not isinstance(amount, (int, float)):
            raise InvalidExpenseAmount(
                "Expense amount must be numeric."
            )

        if amount <= 0:
            raise InvalidExpenseAmount(
                "Expense amount must be greater than zero."
        )

    
    @staticmethod
    def validate_text(value, field_name):

        if not isinstance(value, str):
            raise ValueError(f"{field_name} must be text.")

        if not value.strip():
            raise ValueError(f"{field_name} cannot be empty.") 

    @staticmethod
    def validate_date(expense_date):

        if not isinstance(expense_date, str):
            raise ValueError("Expense date must be text.")

        try:
            date.fromisoformat(expense_date)

        except ValueError:
            raise ValueError("Invalid expense date. Use YYYY-MM-DD.")   

    