import json
from datetime import date,datetime
import csv

def get_valid_amount(message):
    while True:
        try:
            amount = float(input(message))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            return amount

        except ValueError:
            print("Invalid input! Please enter a number.")

def get_valid_text(message):
    while True:
        text = input(message).strip()

        if text:
            return text

        print("This field cannot be empty!")

def load_expenses():
    try:
        with open("expenses.json","r")as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("JSON file is empty or invalid")
        return []

def save_expenses():
    with open("expenses.json","w")as file:
        json.dump(expenses, file, indent=4)


def load_budgets():
    try:
        with open("budgets.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return {}

    except json.JSONDecodeError:
        print("Budget file is empty or invalid.")
        return {}

def save_budgets():
    with open("budgets.json", "w") as file:
        json.dump(budgets, file, indent=4)

expenses = load_expenses()
budgets = load_budgets()

def add_expense():
    expense_date = date.today().strftime("%Y-%m-%d")
    amount = get_valid_amount("Enter expense amount: ₹")
    category = get_valid_text("Enter category: ")
    description = get_valid_text("Enter description: ")

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": expense_date
    }

    expenses.append(expense)
    print("Expense added successfully!")
    save_expenses()

def view_expenses():
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n========== YOUR EXPENSES ==========")

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense {index}")
        print(f"Date        : {expense.get('date', 'Not available')}")
        print(f"Category    : {expense['category']}")
        print(f"Description : {expense['description']}")
        print(f"Amount      : ₹{expense['amount']:.2f}")
        print("-----------------------------------")

def delete_expense():
    if not expenses:
        print("No expenses available to delete.")
        return

    print("\n--- Delete Expense ---")

    for index, expense in enumerate(expenses, start=1):
        print(
            index, ".",
            expense["category"],
            "- ₹", expense["amount"],
            "-", expense["description"]
        )

    try:
        choice = int(input("Enter expense number to delete: "))

        if choice < 1 or choice > len(expenses):
            print("Invalid expense number!")
            return

        deleted_expense = expenses.pop(choice - 1)

        save_expenses()

        print("Expense deleted successfully!")
        print("Deleted:", deleted_expense["description"])

    except ValueError:
        print("Please enter a valid number.")

def edit_expense():
    if not expenses:
        print("No expenses available to edit.")
        return

    print("\n--- Edit Expense ---")

    for index, expense in enumerate(expenses, start=1):
        print(
            index, ".",
            expense["category"],
            "- ₹", expense["amount"],
            "-", expense["description"]
        )

    try:
        choice = int(input("Enter expense number to edit: "))

        if choice < 1 or choice > len(expenses):
            print("Invalid expense number!")
            return

        expense = expenses[choice - 1]

        print("\nEnter new details:")

        new_amount = get_valid_amount("Enter new amount: ₹")

        new_category = get_valid_text("Enter new category: ")
        new_description = get_valid_text("Enter new description: ")

        expense["amount"] = new_amount
        expense["category"] = new_category
        expense["description"] = new_description

        save_expenses()

        print("Expense updated successfully!")

    except ValueError:
        print("Please enter a valid number.")

def search_expenses():
    search_category = input("Enter category to search: ").strip()

    found = False

    print("\n--- Search Results ---")

    for index, expense in enumerate(expenses, start=1):

        if expense["category"].lower() == search_category.lower():

            print("\nExpense Number:", index)
            print("Amount: ₹", expense["amount"])
            print("Category:", expense["category"])
            print("Description:", expense["description"])
            print("Date:", expense.get("date", "Not available"))

            found = True

    if not found:
        print("No expenses found in this category.")

def sort_by_amount():
    if not expenses:
        print("No expenses available to sort.")
        return

    sorted_expenses = sorted(
        expenses,
        key=lambda expense: expense["amount"]
    )

    print("\n--- Expenses Sorted by Amount ---")

    for expense in sorted_expenses:
        print(
            expense["category"],
            "- ₹", expense["amount"],
            "-", expense["description"]
        )

def sort_by_date():
    if not expenses:
        print("No expenses available to sort.")
        return

    sorted_expenses = sorted(
        expenses,
        key=lambda expense: expense.get("date", ""),
        reverse=True
    )

    print("\n--- Expenses Sorted by Date ---")

    for expense in sorted_expenses:
        print(
            expense.get("date", "Not available"),
            "-",
            expense["category"],
            "- ₹", expense["amount"],
            "-", expense["description"]
        )

def show_total():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f'Total spending: ₹{total:.2f}')

def total_expenses():
    if len(expenses)==0:
        print("No expenses recorded")
    else:
        print("Number of expenses recorded=",len(expenses))


def category_summary():
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        category_totals[category] = category_totals.get(category, 0) + amount

    print("\n--- Category-wise Spending ---")

    for category, total in category_totals.items():
        print(category, ": ₹", total)

def monthly_summary():
    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month! Please use YYYY-MM format.")
        return

    total = 0

    for expense in expenses:
        expense_date = expense.get("date", "")

        if expense_date.startswith(month):
            total += expense["amount"]

    print("\n--- Monthly Expense Summary ---")
    print(f"Total spending for {month}: ₹{total:.2f}")

def set_budget():
    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format! Use YYYY-MM.")
        return

    try:
        budget = float(input("Enter your monthly budget: ₹"))

        if budget <= 0:
            print("Budget must be greater than zero.")
            return

        budgets[month] = budget
        save_budgets()

        print("Monthly budget saved successfully!")

    except ValueError:
        print("Please enter a valid number.")


def budget_summary():
    month = input("Enter month (YYYY-MM): ")

    if month not in budgets:
        print("No budget has been set for this month.")
        return

    total = 0

    for expense in expenses:
        expense_date = expense.get("date", "")

        if expense_date.startswith(month):
            total += expense["amount"]

    budget = budgets[month]
    remaining = budget - total

    print("\n--- Monthly Budget Summary ---")
    print("Monthly Budget: ₹", budget)
    print("Total Spent: ₹", total)
    print("Remaining Budget: ₹", remaining)

    if remaining < 0:
        print("WARNING! You have exceeded your budget.")

    else:
        print("You are within your budget.")

def export_to_csv():
    if not expenses:
        print("No expenses available to export.")
        return

    try:
        with open("expenses.csv", "w", newline="") as file:

            fieldnames = [
                "amount",
                "category",
                "description",
                "date"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for expense in expenses:
                writer.writerow({
                    "amount": expense["amount"],
                    "category": expense["category"],
                    "description": expense["description"],
                    "date": expense.get("date", "Not available")
                })

        print("Expenses exported successfully to expenses.csv!")

    except OSError:
        print("Unable to create the CSV file.")

while True:
    print("\n" + "=" * 40)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 40)

    print("\n--- Expense Management ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Edit Expense")
    print("4. Delete Expense")
    print("5. Search Expenses")

    print("\n--- Expense Analysis ---")
    print("6. Sort by Amount")
    print("7. Sort by Date")
    print("8. Show Total Spending")
    print("9. Total Number of Expenses")
    print("10. Category-wise Summary")
    print("11. Monthly Expense Summary")

    print("\n--- Budget Management ---")
    print("12. Set Monthly Budget")
    print("13. View Budget Summary")

    print("\n--- Other Options ---")
    print("14. Export Expenses to CSV")
    print("15. Exit")

    print("=" * 40)

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        edit_expense()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        search_expenses()
    elif choice == "6":
        sort_by_amount()
    elif choice == "7":
        sort_by_date()
    elif choice == "8":
        show_total()
    elif choice == "9":
        total_expenses()
    elif choice == "10":
        category_summary()
    elif choice == "11":
        monthly_summary()
    elif choice == "12":
        set_budget()
    elif choice == "13":
        budget_summary()
    elif choice == "14":
        export_to_csv()
    elif choice == "15":
        print("Thank you for using Personal Expense Tracker!")
        break
    else:
        print("Invalid choice. Please try again.")