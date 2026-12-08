import csv
def export_to_csv(expenses):
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["amount", "category", "date", "note"]
        )
        writer.writeheader()
        writer.writerows(expenses)
    print("Export completed!")