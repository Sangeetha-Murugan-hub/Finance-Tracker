# finance/main.py
from finance import income, expense, summary

def menu():
    while True:
        print("\n1. Add Income\n2. Add Expense\n3. Show Summary\n4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            amt = float(input("Enter income amount: "))
            src = input("Enter source: ")
            income.add_income(amt, src)
        elif choice == "2":
            amt = float(input("Enter expense amount: "))
            cat = input("Enter category: ")
            expense.add_expense(amt, cat)
        elif choice == "3":
            summary.show_summary()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
