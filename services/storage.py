import json
from models.expense import Expense
import shutil
import os
import logging
from services.exceptions import BackupError


def backup_expenses():

    source = "data/expenses.json"
    destination = "data/backups/expenses_backup.json"

    try:
        if not os.path.exists(source):
            logging.warning("No expense file found to back up")
            return True

        os.makedirs("data/backups", exist_ok=True)

        shutil.copy2(source, destination)

        logging.info("Expense backup created successfully!")
        print("Expense backup created successfully!")
        return True

    except OSError as error:

        logging.error(f"Expense backup failed: {error}")
        raise BackupError(
            f"Unable to create expense backup: {error}"
        ) from error

def save_expenses(expenses):
    temporary_file = "data/expenses.tmp"
    original_file = "data/expenses.json"

    try:
        data = [expense.to_dict() for expense in expenses]

        with open(temporary_file, "w") as file:
            json.dump(data, file, indent=4)
            file.flush()
            os.fsync(file.fileno())

        backup_expenses()

        os.replace(temporary_file, original_file)

    except (OSError, BackupError) as error:

        logging.error(f"Expenses saving failed : {error}")

        print(f"ERROR: Unable to save expenses: {error}")

        try:
            if os.path.exists(temporary_file):
                os.remove(temporary_file)

        except OSError:
            pass

        return False
    print("Expense saved successfully")
    return True    

    
def load_expenses():

        try:
            with open ("data/expenses.json", "r" ) as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("Invalid expenses file format.")

            expenses = []

            for index, item in enumerate(data, start = 1 ):

                try:
                    expense = Expense.from_dict(item)
                    expenses.append(expense)

                except (ValueError , TypeError, KeyError ) as error:
                    print(f"WARNING: Expense record {index} Skipped: {error}")        

            return expenses
        except FileNotFoundError:

            return[]
        
        except json.JSONDecodeError:
            print("ERROR: Your expenses file is corrupted")
            print("Please repair Or restore the file before continuing.")

            raise


def restore_expenses():
    backup_file = "data/backups/expenses_backup.json"
    original_file = "data/expenses.json"
    temporary_file = "data/expenses_restore.tmp"

    if not os.path.exists(backup_file):
        print("No backup file found.")
        return False

    try:
        # Validate backup contents
        with open(backup_file, "r") as file:
            data = json.load(file)

        if not isinstance(data, list):
            print("Backup file has an invalid format.")
            return False

        # Copy backup into temporary file
        shutil.copy2(backup_file, temporary_file)

        # Replace original file
        os.replace(temporary_file, original_file)

        print("Expenses restored successfully!")
        return True

    except (OSError, json.JSONDecodeError) as error:
        print(f"Unable to restore expenses: {error}")

        if os.path.exists(temporary_file):
            os.remove(temporary_file)

        return False