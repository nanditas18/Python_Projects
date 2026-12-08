from calendar import month
from expenses import add_expense, view_expenses
import expenses
from reports import monthly_summary
from storage import load_expenses

def main():
    expenses = load_expenses()
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            month = input("Enter month (MM): ")
            year = input("Enter year (YYYY): ")
            monthly_summary(expenses, month, year)
        elif choice == "4":
            break

if __name__ == "__main__":
    main()