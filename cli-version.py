# Personal Expense Tracker (CLI Version)

expenses = []   # Step 1: main data structure


def generate_id():
    return len(expenses) + 1


def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    note = input("Enter note: ")

    expense = {
        "id": generate_id(),
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    }

    expenses.append(expense)
    print("Expense added successfully!\n")


def view_expenses():
    if len(expenses) == 0:
        print("No expenses found.\n")
        return

    for e in expenses:
        print(f"ID: {e['id']}, Date: {e['date']}, Category: {e['category']}, "
              f"Amount: {e['amount']}, Note: {e['note']}")
    print()


def total_and_average():
    if len(expenses) == 0:
        print("No expenses to calculate.\n")
        return

    total = 0
    for e in expenses:
        total += e["amount"]

    average = total / len(expenses)

    print(f"Total Expense: {total}")
    print(f"Average Expense: {average}\n")


def category_summary():
    summary = {}

    for e in expenses:
        cat = e["category"]
        summary[cat] = summary.get(cat, 0) + e["amount"]

    print("Category-wise Summary:")
    for cat, amt in summary.items():
        print(f"{cat}: {amt}")
    print()


def filter_by_month():
    month = input("Enter month (MM): ")

    found = False
    for e in expenses:
        if e["date"][5:7] == month:
            print(e)
            found = True

    if not found:
        print("No expenses found for this month.")
    print()


def delete_expense():
    exp_id = int(input("Enter expense ID to delete: "))

    for i in range(len(expenses)):
        if expenses[i]["id"] == exp_id:
            expenses.pop(i)
            print("Expense deleted.\n")
            return

    print("Expense ID not found.\n")


def budget_check():
    if len(expenses) == 0:
        print("No expenses recorded.\n")
        return

    budget = float(input("Enter your budget: "))
    total = sum(e["amount"] for e in expenses)

    if total > budget:
        print("You are over budget!\n")
    elif total >= 0.8 * budget:
        print("Warning: You are close to your budget limit.\n")
    else:
        print("Good job! Your spending is under control.\n")


# Main Menu
while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total & Average Expense")
    print("4. Category Summary")
    print("5. Filter by Month")
    print("6. Delete Expense")
    print("7. Budget Check")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_and_average()
    elif choice == "4":
        category_summary()
    elif choice == "5":
        filter_by_month()
    elif choice == "6":
        delete_expense()
    elif choice == "7":
        budget_check()
    elif choice == "0":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Try again.\n")
