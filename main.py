import os
from datetime import datetime

FILE_NAME = "expenses.txt"


# ---------------- LOAD EXPENSES ----------------
def load_expenses():
    expenses = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            lines = file.readlines()

            for line in lines:
                data = line.strip().split(",")

                if len(data) == 4:
                    try:
                        expense = {
                            "date": data[0],
                            "category": data[1],
                            "amount": float(data[2]),
                            "description": data[3]
                        }
                        expenses.append(expense)
                    except ValueError:
                        continue  # Skip corrupted lines

    return expenses


expenses = load_expenses()


# ---------------- SAVE EXPENSES ----------------
def save_expenses():
    try:
        with open(FILE_NAME, "w") as file:
            for expense in expenses:
                # Replace commas with spaces in category and description just in case
                category = str(expense["category"]).replace(",", " ")
                description = str(expense["description"]).replace(",", " ")
                file.write(f"{expense['date']},{category},{expense['amount']},{description}\n")
    except Exception as e:
        print(f"Error saving expenses: {e}")


# ---------------- ADD EXPENSE ----------------
def add_expense():
    print("\n--- Add New Expense ---")
    
    # 1. Input Date
    while True:
        date_input = input("Enter date (YYYY-MM-DD, press Enter for today): ").strip()
        if not date_input:
            date_str = datetime.now().strftime("%Y-%m-%d")
            break
        try:
            # Validate format
            valid_date = datetime.strptime(date_input, "%Y-%m-%d")
            date_str = valid_date.strftime("%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format! Please use YYYY-MM-DD.")

    # 2. Input Category
    while True:
        category = input("Enter category (e.g., Food, Travel, Utilities): ").strip()
        if not category:
            print("Category cannot be empty!")
            continue
        category = category.replace(",", " ")  # Sanitize CSV
        break

    # 3. Input Amount
    while True:
        amount_input = input("Enter amount: ").strip()
        try:
            amount = float(amount_input)
            if amount <= 0:
                print("Amount must be greater than zero!")
                continue
            break
        except ValueError:
            print("Amount must be a numeric value!")

    # 4. Input Description
    description = input("Enter description: ").strip()
    if not description:
        description = "No description"
    description = description.replace(",", " ")  # Sanitize CSV

    # Create & Save
    new_expense = {
        "date": date_str,
        "category": category,
        "amount": amount,
        "description": description
    }
    expenses.append(new_expense)
    save_expenses()
    print(f"\nExpense of ${amount:.2f} in category '{category}' added successfully!")


# ---------------- VIEW EXPENSES ----------------
def view_expenses():
    print("\n--- View All Expenses ---")
    if not expenses:
        print("No expenses found. You can add one from the menu.")
        return

    # Table Header
    print(f"{'No.':<4} | {'Date':<10} | {'Category':<15} | {'Amount':<10} | {'Description':<25}")
    print("-" * 75)
    for idx, exp in enumerate(expenses, 1):
        print(f"{idx:<4} | {exp['date']:<10} | {exp['category']:<15} | ${exp['amount']:<9.2f} | {exp['description']:<25}")
    print("-" * 75)


# ---------------- VIEW EXPENSE SUMMARY ----------------
def view_summary():
    print("\n--- Expense Summary ---")
    if not expenses:
        print("No expenses recorded to summarize.")
        return

    total = sum(exp["amount"] for exp in expenses)
    print(f"Total Spent: ${total:.2f}")
    print("-" * 35)

    # Category breakdown
    category_totals = {}
    for exp in expenses:
        cat = exp["category"]
        category_totals[cat] = category_totals.get(cat, 0.0) + exp["amount"]

    print(f"{'Category':<15} | {'Spent':<10} | {'Percentage':<10}")
    print("-" * 42)
    for cat, amt in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
        percentage = (amt / total) * 100
        print(f"{cat:<15} | ${amt:<9.2f} | {percentage:>8.1f}%")
    print("-" * 42)


# ---------------- FILTER EXPENSES BY CATEGORY ----------------
def filter_expenses_by_category():
    print("\n--- Filter Expenses by Category ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    search_cat = input("Enter category to search: ").strip().lower()
    if not search_cat:
        print("Search query cannot be empty!")
        return

    filtered = [exp for exp in expenses if search_cat in exp["category"].lower()]

    if not filtered:
        print(f"No expenses found matching category '{search_cat}'.")
        return

    # Table Header
    print(f"{'Date':<10} | {'Category':<15} | {'Amount':<10} | {'Description':<25}")
    print("-" * 70)
    for exp in filtered:
        print(f"{exp['date']:<10} | {exp['category']:<15} | ${exp['amount']:<9.2f} | {exp['description']:<25}")
    print("-" * 70)
    filtered_total = sum(exp["amount"] for exp in filtered)
    print(f"Total for search matching '{search_cat}': ${filtered_total:.2f}")


# ---------------- DELETE EXPENSE ----------------
def delete_expense():
    print("\n--- Delete Expense ---")
    if not expenses:
        print("No expenses recorded to delete.")
        return

    view_expenses()

    while True:
        choice = input("\nEnter the No. of the expense you want to delete (or press Enter to cancel): ").strip()
        if not choice:
            print("Delete operation cancelled.")
            return
        try:
            idx = int(choice)
            if 1 <= idx <= len(expenses):
                removed = expenses.pop(idx - 1)
                save_expenses()
                print(f"\nSuccessfully deleted expense: {removed['date']} - {removed['category']}: ${removed['amount']:.2f}")
                return
            else:
                print(f"Invalid index! Please enter a number between 1 and {len(expenses)}.")
        except ValueError:
            print("Please enter a valid number.")


# ---------------- MAIN MENU ----------------
if __name__ == "__main__":
    while True:
        print("\n========== Expense Tracker ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Expense Summary")
        print("4. Filter Expenses by Category")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_summary()
        elif choice == "4":
            filter_expenses_by_category()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Exiting program... Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")