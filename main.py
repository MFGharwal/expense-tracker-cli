from expense_manager import ExpenseManager

def main():
    manager = ExpenseManager()

    while True:
        print("\n============================")
        print("       Expense Tracker")
        print("============================")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            amount = input("Amount: ")
            category = input("Category: ")
            date = input("Date (YYYY-MM-DD): ")
            manager.add_expense(amount, category, date)
            print("Expense added.")
        elif choice == "2":
            manager.view_expenses()
        elif choice == "3":
            month = input("Enter month (YYYY-MM): ")
            manager.monthly_summary(month)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
