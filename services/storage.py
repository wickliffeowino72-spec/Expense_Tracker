import json
from models.expense import Expense
import shutil
import os

def backup_expenses():

    source = "data/expenses.json"
    destination = "data/backups/expenses_backup.json"

    if os.path.exists(source):

        os.makedirs("data/backups", exist_ok=True)

        shutil.copy2(source, destination)

        print("Expense backup created successfully!")


def save_expenses(expenses):
    temporary_file = "data/expenses.tmp"
    original_file = "data/expenses.json"

    try:
        data = [expense.to_dict() for expense in expenses]

        # Write updated data to temporary file
        with open(temporary_file, "w") as file:
            json.dump(data, file, indent=4)
            file.flush()
            os.fsync(file.fileno())

        # Back up original data
        backup_expenses()

        # Replace original file
        os.replace(temporary_file, original_file)

    except OSError as error:
        print(f"ERROR: Unable to save expenses: {error}")

        try:
            if os.path.exists(temporary_file):
                os.remove(temporary_file)

        except OSError:
            pass

        return False


    print("Expenses saved successfully!") 
    return True     

def load_expenses():

    try:
        with open ("data/expenses.json", "r" ) as file:
           data = json.load(file)

        return [Expense.from_dict(item)for item in data ]

    except FileNotFoundError:
             
             return[] 
    except json.JSONDecodeError:
         print("ERROR :Your expenses file is corrupted.")
         print("Please repair or restore the file before continuing.")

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