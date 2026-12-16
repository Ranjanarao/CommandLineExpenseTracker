import csv
from datetime import datetime
from pathlib import Path

FILE = Path(__file__).with_name("expenses.csv")


def add_expense():
    print("\n--- Add New Expense ---")

    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        return

    category = input("Enter category (Food, Travel, Shopping etc.): ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount (Rs.): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid amount.")
        return

    file_exists = FILE.exists()

    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Date", "Category", "Description", "Amount"])

        writer.writerow([date, category, description, amount])

    print("Expense added successfully!")


def view_expenses():
    print("\n--- All Expenses ---")

    if not FILE.exists():
        print("No expenses recorded yet.")
        return

    with open(FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        expenses = list(reader)

    if not expenses:
        print("No expenses recorded yet.")
        return

    for expense in expenses:
        print(
            f"{expense['Date']} | "
            f"{expense['Category']} | "
            f"{expense['Description']} | "
            f"Rs. {float(expense['Amount']):.2f}"
        )


def monthly_summary():
    print("\n--- Monthly Expense Summary ---")

    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format!")
        return

    if not FILE.exists():
        print("No expenses recorded yet.")
        return

    total = 0
    count = 0
    category_totals = {}

    with open(FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            if expense["Date"].startswith(month):
                amount = float(expense["Amount"])
                total += amount
                count += 1

                category = expense["Category"]
                category_totals[category] = (
                    category_totals.get(category, 0) + amount
                )

    if count == 0:
        print("No expenses found for this month.")
        return

    print(f"\nMonth: {month}")
    print(f"Total Expenses: Rs. {total:.2f}")
    print(f"Number of Expenses: {count}")

    print("\nCategory-wise Expenses:")
    for category, amount in category_totals.items():
        print(f"{category}: Rs. {amount:.2f}")


def main():
    while True:
        print("\n================================")
        print("     COMMAND LINE EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Monthly Summary")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_summary()
        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()