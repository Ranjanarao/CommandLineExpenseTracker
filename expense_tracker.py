import csv
from datetime import datetime
from pathlib import Path

FILE = Path(__file__).with_name("expenses.csv")

FIELDS = ["Date", "Category", "Amount", "Note"]


# Read old and new CSV formats
def load_expenses():
    if not FILE.exists():
        return []

    expenses = []

    with open(FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            date = (row.get("Date") or "").strip()
            category = (row.get("Category") or "").strip()

            amount = (row.get("Amount") or "").strip()
            note = (
                row.get("Note")
                or row.get("Description")
                or ""
            ).strip()

            # Correct old CSV records if Amount and Note are swapped
            try:
                float(amount)
            except ValueError:
                try:
                    float(note)
                    amount, note = note, amount
                except ValueError:
                    print("Skipping invalid expense record.")
                    continue

            expenses.append({
                "Date": date,
                "Category": category,
                "Amount": amount,
                "Note": note
            })

    return expenses


# Save all expenses in one standard CSV format
def save_expenses(expenses):
    with open(FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()

        for item in expenses:
            writer.writerow(item)


# Add a new expense
def add_expense():
    print("\n--- ADD NEW EXPENSE ---")

    date = input(
        "Enter date (YYYY-MM-DD) or press Enter for today: "
    ).strip()

    if not date:
        date = datetime.today().strftime("%Y-%m-%d")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Error: Invalid date. Use YYYY-MM-DD.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Error: Category cannot be empty.")
        return

    try:
        amount = float(input("Enter amount (Rs.): "))

        if amount <= 0:
            print("Error: Amount must be greater than zero.")
            return

    except ValueError:
        print("Error: Please enter a valid number.")
        return

    note = input("Enter expense note: ").strip()

    if not note:
        print("Error: Note cannot be empty.")
        return

    expenses = load_expenses()

    new_expense = {
        "Date": date,
        "Category": category,
        "Amount": str(amount),
        "Note": note
    }

    expenses.append(new_expense)

    save_expenses(expenses)

    print("\nExpense added successfully!")


# Display all expenses
def view_expenses():
    print("\n--- ALL EXPENSES ---")

    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        return

    for item in expenses:
        print(
            f"Date: {item['Date']} | "
            f"Category: {item['Category']} | "
            f"Amount: Rs. {float(item['Amount']):.2f} | "
            f"Note: {item['Note']}"
        )


# Generate monthly expense summary
def monthly_summary():
    print("\n--- MONTHLY EXPENSE SUMMARY ---")

    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Error: Use YYYY-MM format.")
        return

    expenses = load_expenses()

    monthly = []

    for item in expenses:
        try:
            datetime.strptime(item["Date"], "%Y-%m-%d")

            if item["Date"].startswith(month):
                monthly.append(item)

        except ValueError:
            continue

    if not monthly:
        print("No expenses found for this month.")
        return

    total = sum(float(item["Amount"]) for item in monthly)

    category_totals = {}

    for item in monthly:
        category = item["Category"]
        amount = float(item["Amount"])

        category_totals[category] = (
            category_totals.get(category, 0) + amount
        )

    largest = max(
        monthly,
        key=lambda item: float(item["Amount"])
    )

    print("\n========== MONTHLY REPORT ==========")
    print("Month:", month)
    print(f"Total Spent: Rs. {total:.2f}")
    print("Number of Expenses:", len(monthly))

    print("\n--- CATEGORY-WISE TOTAL ---")

    for category, amount in category_totals.items():
        print(f"{category}: Rs. {amount:.2f}")

    print("\n--- LARGEST EXPENSE ---")
    print("Category:", largest["Category"])
    print(f"Amount: Rs. {float(largest['Amount']):.2f}")
    print("Note:", largest["Note"])
    print("Date:", largest["Date"])

    print("===================================")


# Main menu
def main():
    while True:
        print("\n================================")
        print("   COMMAND LINE EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Monthly Summary")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            monthly_summary()

        elif choice == "4":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1-4.")


if __name__ == "__main__":
    main()
