import json

class ExpenseManager:
    def __init__(self, file_path="data.json"):
        self.file_path = file_path
        self.data = self._load()

    def _load(self):
        try:
            with open(self.file_path, "r") as f:
                return json.load(f)
        except:
            return {"expenses": []}

    def _save(self):
        with open(self.file_path, "w") as f:
            json.dump(self.data, f, indent=4)

    def add_expense(self, amount, category, date):
        try:
            amount = float(amount)
        except:
            print("Invalid amount.")
            return

        self.data["expenses"].append({
            "amount": amount,
            "category": category,
            "date": date
        })
        self._save()

    def view_expenses(self):
        if not self.data["expenses"]:
            print("No expenses yet.")
            return
        for exp in self.data["expenses"]:
            print(f"{exp['date']} | ${exp['amount']} | {exp['category']}")

    def monthly_summary(self, month):
        total = 0
        for exp in self.data["expenses"]:
            if exp["date"].startswith(month):
                total += exp["amount"]
        print(f"Total for {month}: ${total}")
