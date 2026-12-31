class ExpenseError(Exception):
    """Base exception for Expense Tracker."""


class InvalidExpenseAmount(ExpenseError):
    """Raised when an expense amount is invalid."""


class ExpenseNotFound(ExpenseError):
    """Raised when an expense cannot be found."""


class BackupError(ExpenseError):
    """Raised when expense backup fails."""