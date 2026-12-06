# Save the Penny — Personal Expense Tracker

A gamified, menu-driven Python personal expense tracker featuring a virtual pet named **Piggy** whose mood dynamically changes based on your monthly budget usage. Track daily expenses, unlock achievement badges, visualize category-wise spending with pie charts, and persist monthly records to CSV.

## Game Rules & Virtual Pet Mechanics

### Piggy's Mood Levels

| Budget Used | Piggy's Mood | Message | 
| ----- | ----- | ----- | 
| **Below 50%** | Happy | `"Great going!"` | 
| **50% to below 80%** | Okay | `"Keep an eye on it."` | 
| **80% to 100%** | Worried | `"Slow down!"` | 
| **Above 100%** | Broke | `"Piggy is empty!"` | 

### Achievement Badges

| Badge | How to Earn It | 
| ----- | ----- | 
| **First Step** | Add your first expense | 
| **Record Keeper** | Add 10 expenses | 
| **Smart Saver** | Have 10 or more expenses and use less than 80% of the budget | 

## Features & Menu Options

| Option | Feature | Description | 
| ----- | ----- | ----- | 
| **1** | **Add expense** | Adds an expense with amount (`> 0`), category (`Food`, `Travel`, `Study`, `Fun`, `Other`), note, and today's date (`datetime`) automatically. | 
| **2** | **Show expenses** | Displays all recorded expenses for the current month. | 
| **3** | **Summary** | Displays total spent, money left, and percentage of monthly budget used. | 
| **4** | **Piggy's mood** | Evaluates current spending against the budget and displays Piggy's mood and message. | 
| **5** | **My badges** | Lists all earned badges based on expense count and budget discipline. | 
| **6** | **Pie chart** | Draws a category-wise spending pie chart using `matplotlib`. | 
| **0** | **Save and exit** | Saves all expenses to a CSV file using `pandas` and exits safely. | 

## Project Structure

```
save-the-penny/
├── expense_tracker.py    # User-defined module with ExpenseTracker class & game logic
├── main.py               # Menu-driven CLI loop and input/file error handling
├── expenses.csv          # Saved monthly expense records (auto-loaded on startup)
└── README.md             # Project documentation

```

## Requirements & Setup

* **Python Version:** Python 3.8 or higher

* **Libraries Used:**

  * `datetime` (built-in) — automatic date stamping for expenses

  * `pandas` — reading and writing expense records to CSV

  * `matplotlib` — plotting category-wise spending pie charts

### Installation & Running

1. Install required third-party packages:

   ```
   pip install pandas matplotlib
   
   ```

2. Clone or download this repository:

   ```
   git clone https://github.com/<your-username>/save-the-penny.git
   cd save-the-penny
   
   ```

3. Run the application:

   ```
   python main.py
   
   ```

## Sample Input & Output

```
Enter monthly budget:
>> 3000

==== SAVE THE PIGGY ====
1. Add expense
2. Show expenses
3. Summary
4. Piggy's mood
5. My badges
6. Pie chart
0. Save and exit
Enter your choice:
>> 1
Enter amount:
>> 1800
Enter category:
>> Food
Enter note:
>> Mess fee
Expense added.

Enter your choice:
>> 3
Total spent: 1800
Money left: 1200
Budget used: 60%

Enter your choice:
>> 4
Piggy is Okay: Keep an eye on it.

Enter your choice:
>> 5
Badges: First Step

```

## Technical Highlights & Error Handling

* **Data Structures & OOP:** Uses a tuple for fixed categories `("Food", "Travel", "Study", "Fun", "Other")`, a list of dictionaries to store expense entries, and an `ExpenseTracker` class inside a separate user-defined module.

* **Validation & Exception Handling:**

  * Rejects monthly budgets or expense amounts that are `<= 0` or non-numeric.

  * Validates expense categories against the allowed category tuple.

  * Handles missing CSV files cleanly on first startup without crashing.

  * Handles invalid menu choices with clear feedback.
