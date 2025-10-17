import json
from datetime import datetime

class ExpenseTracker:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
        self.expenses = self.load_expenses()

    def load_expenses(self):
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def save_expenses(self):
        with open(self.filename, "w") as f:
            json.dump(self.expenses, f, indent=4)

    def add_expense(self, amount: float, category: str, description: str = ""):
        expense = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.expenses.append(expense)
        self.save_expenses()
        print(f"Added expense: {expense}")

    def show_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return
        for e in self.expenses:
            print(f"{e['date']} | {e['category']} | {e['amount']} | {e['description']}")

    def total_expenses(self):
        total = sum(e["amount"] for e in self.expenses)
        print(f"Total expenses: {total}")
        return total

if __name__ == "__main__":
    tracker = ExpenseTracker()
    
    while True:
        print("\n1. Add Expense\n2. Show Expenses\n3. Total Expenses\n4. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            description = input("Enter description (optional): ")
            tracker.add_expense(amount, category, description)
        elif choice == "2":
            tracker.show_expenses()
        elif choice == "3":
            tracker.total_expenses()
        elif choice == "4":
            break
        else:
            print("Invalid choice! Try again.")
