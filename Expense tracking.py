import os
from datetime import datetime
import matplotlib.pyplot as plt
import pandas as pd

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")


class ExpenseTracker:
    """Manages monthly budget, expenses, Piggy's mood, badges, CSV storage, and charts."""

    def __init__(self, monthly_budget: float, csv_file: str = "expenses.csv"):
        if monthly_budget <= 0:
            raise ValueError("Monthly budget must be greater than zero.")
        self.monthly_budget = float(monthly_budget)
        self.csv_file = csv_file.strip() or "expenses.csv"
        self.expenses: list[dict] = []
        self.load_expenses()

    def load_expenses(self) -> None:
        if not os.path.exists(self.csv_file):
            self.expenses = []
            return

        try:
            df = pd.read_csv(self.csv_file)
            if df.empty:
                self.expenses = []
                return

            loaded_expenses = []
            for _, row in df.iterrows():
                amount = float(row["amount"])
                category = str(row["category"]).strip().title()
                note = "" if pd.isna(row["note"]) else str(row["note"]).strip()
                date_str = str(row["date"]).strip()
                if amount > 0 and category in CATEGORIES:
                    loaded_expenses.append({
                        "date": date_str,
                        "amount": amount,
                        "category": category,
                        "note": note,
                    })
            self.expenses = loaded_expenses
        except Exception as exc:
            raise RuntimeError(f"Could not read CSV file '{self.csv_file}': {exc}") from exc

    def save_expenses(self) -> str:
        columns = ["date", "amount", "category", "note"]
        df = pd.DataFrame(self.expenses, columns=columns)
        df.to_csv(self.csv_file, index=False)
        return self.csv_file

    def add_expense(self, amount: float, category: str, note: str = "") -> dict:
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        normalized_category = category.strip().title()
        if normalized_category not in CATEGORIES:
            raise ValueError(
                f"Invalid category '{category}'. Allowed categories: {', '.join(CATEGORIES)}"
            )

        record = {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "amount": float(amount),
            "category": normalized_category,
            "note": note.strip(),
        }
        self.expenses.append(record)
        return record

    def total_spent(self) -> float:
        return sum(item["amount"] for item in self.expenses)

    def money_left(self) -> float:
        return self.monthly_budget - self.total_spent()

    def budget_used_percent(self) -> float:
        return (self.total_spent() / self.monthly_budget) * 100.0

    def piggy_mood(self) -> tuple[str, str]:
        used = self.budget_used_percent()
        if used < 50:
            return "Happy", "Great going!"
        elif used < 80:
            return "Okay", "Keep an eye on it."
        elif used <= 100:
            return "Worried", "Slow down!"
        else:
            return "Broke", "Piggy is empty!"

    def earned_badges(self) -> list[str]:
        badges = []
        count = len(self.expenses)
        used = self.budget_used_percent()

        if count >= 1:
            badges.append("First Step")
        if count >= 10:
            badges.append("Record Keeper")
        if count >= 10 and used < 80:
            badges.append("Smart Saver")
        return badges

    def plot_category_pie(self) -> None:
        if not self.expenses:
            raise ValueError("No expenses recorded yet to draw a pie chart.")

        df = pd.DataFrame(self.expenses)
        category_totals = df.groupby("category")["amount"].sum()
        category_totals = category_totals[category_totals > 0]

        plt.figure(figsize=(7, 7))
        plt.pie(
            category_totals.values,
            labels=category_totals.index,
            autopct="%1.1
