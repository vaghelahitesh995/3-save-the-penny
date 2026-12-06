from expense_tracker import CATEGORIES, ExpenseTracker


def get_positive_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if value <= 0:
                print("Value must be greater than zero. Please try again.")
                continue
            return value
        except ValueError:
            print("Invalid amount. Please enter a numeric value greater than zero.")


def get_valid_category() -> str:
    while True:
        print(f"Available categories: {', '.join(CATEGORIES)}")
        choice = input("Enter category:\n>> ").strip().title()
        if choice in CATEGORIES:
            return choice
        print("Invalid category. Please choose one of the allowed categories.")


def show_menu() -> None:
    print("\nSAVE THE PIGGY =====")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Summary")
    print("4. Piggy's mood")
    print("5. My badges")
    print("6. Pie chart")
    print("0. Save and exit")


def main() -> None:
    csv_filename = input("Enter monthly CSV file name (default: expenses.csv):\n>> ").strip()
    if not csv_filename:
        csv_filename = "expenses.csv"

    monthly_budget = get_positive_float("Enter monthly budget:\n>> ")

    try:
        tracker = ExpenseTracker(monthly_budget=monthly_budget, csv_file=csv_filename)
    except RuntimeError as err:
        print(f"Error loading CSV: {err}")
        return

    if tracker.expenses:
        print(f"Loaded {len(tracker.expenses)} expense(s) from '{tracker.csv_file}'.")

    while True:
        show_menu()
        option = input("Enter your choice:\n>> ").strip()

        if option == "1":
            amount = get_positive_float("Enter amount:\n>> ")
            category = get_valid_category()
            note = input("Enter note:\n>> ").strip()
            try:
                tracker.add_expense(amount=amount, category=category, note=note)
                print("Expense added.")
            except ValueError as err:
                print(f"Error: {err}")

        elif option == "2":
            if not tracker.expenses:
                print("No expenses recorded yet.")
            else:
                print("\n--- Expenses ---")
                for idx, exp in enumerate(tracker.expenses, start=1):
                    amt_str = int(exp["amount"]) if exp["amount"].is_integer() else exp["amount"]
                    note_str = f" ({exp['note']})" if exp["note"] else ""
                    print(f"{idx}. {exp['date']} | {exp['category']} | {amt_str}{note_str}")

        elif option == "3":
            spent = tracker.total_spent()
            left = tracker.money_left()
            used = tracker.budget_used_percent()

            spent_disp = int(spent) if spent.is_integer() else round(spent, 2)
            left_disp = int(left) if left.is_integer() else round(left, 2)
            used_disp = int(used) if used.is_integer() else round(used, 1)

            print(f"Total spent: {spent_disp}")
            print(f"Money left: {left_disp}")
            print(f"Budget used: {used_disp}%")

        elif option == "4":
            mood, message = tracker.piggy_mood()
            print(f"Piggy is {mood}: {message}")

        elif option == "5":
            badges = tracker.earned_badges()
            if badges:
                print(f"Badges: {', '.join(badges)}")
            else:
                print("Badges: None")

        elif option == "6":
            try:
                tracker.plot_category_pie()
            except ValueError as err:
                print(f"Error: {err}")
            except Exception as err:
                print(f"Chart error: {err}")

        elif option == "0":
            try:
                saved = tracker.save_expenses()
                print(f"Expenses saved to '{saved}'. See you next time!")
            except Exception as err:
                print(f"Failed to save CSV: {err}")
            break

        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
