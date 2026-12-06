# Mini Project 3: Save the Penny (Personal Expense Tracker)

# Problem
Pocket money often runs out before the end of the month without clear visibility into where funds were spent, making budgeting difficult to sustain.
A simple, engaging way is needed to log daily expenses against a monthly budget, track spending categories, and encourage disciplined saving habits

# Method
Built a menu-driven Python expense tracker using a while and if-elif-else loop, a tuple of allowed categories (Food, Travel, Study, Fun, Other), a list of dictionaries for expenses, and an OOP class inside a user-defined module.
Used datetime for automatic expense dates, pandas to load and save monthly expense records to CSV, and matplotlib to plot a category-wise spending pie chart.
Implemented mood rules based on budget usage (Below 50%, 50% to below 80%, 80% to 100%, and Above 100%), badge milestones (First Step, Record Keeper, Smart Saver), and input validation for positive amounts, valid categories, menu choices, and missing files.

# Result
The application successfully tracks a positive monthly budget, adds dated expenses, displays all recorded entries, and computes total spent, remaining balance, and percentage of budget used.
Piggy's mood and message update dynamically according to budget consumption, badges unlock as spending milestones are met, category charts render cleanly, and data persists across sessions via CSV.

# Conclusion
Save the Penny turns routine expense tracking into an interactive monthly habit by combining practical budgeting summaries and CSV persistence with visual feedback through Piggy's mood and badges. 
It demonstrates clean modular Python design, data handling, visualization, and error handling in a compact CLI tool
