def monthly_summary(expenses, month, year):
    total = 0
    for expense in expenses:
        date = expense["date"]
        if date[5:7] == month and date[:4] == year:
            total += expense["amount"]
    print(f"Total expenses: ₹{total:.2f}")