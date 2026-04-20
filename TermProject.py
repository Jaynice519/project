def load_expenses(filename):
    expenses = []
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 2:
                    category = parts[0]
                    amount = float(parts[1])
                    expenses.append([category, amount])
    except FileNotFoundError:
        pass
    return expenses


def save_expenses(filename, expenses):
    with open(filename, "w") as file:
        for expense in expenses:
            file.write(f"{expense[0]},{expense[1]}\n")


def add_expense(expenses):
    category = input("Enter expense category: ")
    try:
        amount = float(input("Enter expense amount: "))
        expenses.append([category, amount])
        print("Expense added successfully.\n")
    except ValueError:
        print("Invalid amount. Please enter a number.\n")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.\n")
        return

    print("\nExpenses:")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense[0]} - ${expense[1]:.2f}")
    print()


def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense[1]
    print(f"Total spending: ${total:.2f}\n")


def find_largest_expense(expenses):
    if not expenses:
        print("No expenses recorded.\n")
        return

    largest = expenses[0]
    for expense in expenses:
        if expense[1] > largest[1]:
            largest = expense

    print(f"Largest expense: {largest[0]} - ${largest[1]:.2f}\n")


def main():
    filename = "expenses.txt"
    expenses = load_expenses(filename)

    while True:
        print("==== Personal Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Spending")
        print("4. Find Largest Expense")
        print("5. Save and Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            calculate_total(expenses)
        elif choice == "4":
            find_largest_expense(expenses)
        elif choice == "5":
            save_expenses(filename, expenses)
            print("Expenses saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
