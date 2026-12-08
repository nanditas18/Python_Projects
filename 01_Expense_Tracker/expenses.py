def add_expense(expenses):
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    date = input("Enter date: ")
    note = input("Enter note: ")

    expense = {
        "amount": amount,
        "category": category,
        "date": date,
        "note": note
    }
    expenses.append(expense)
    print("Expense added!")

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
    for expense in expenses:
        print(f"Amount: ₹{expense['amount']:.2f}, Category: {expense['category']}, Date: {expense['date']}, Note: {expense['note']}")