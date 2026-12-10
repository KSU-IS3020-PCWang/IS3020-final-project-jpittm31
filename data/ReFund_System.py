import csv
import math
from datetime import datetime

Categories = ("Food Delivery", "Impulse Shopping", "Subscriptions", "In-App Purchases", "Other")
Cut_back_percents = (10,25,50)
Expenses_file = "expenses.csv"
Goal_file = "goal.csv"
Expense_Fields = ("date", "amount", "category","note")
Goal_Fields = ("name", "target")
Bar_Width = 20

def month_of(date_text):
    "Return the MM-YYYY month for a date written as MM-DD-YYYY."
    return date_text[:2] + "-" + date_text[6:]

def get_amount(prompt):
    "Ask for a positive dollar amount and return it as a float"
    while True:
        try:
            amount = float(input(prompt))
            if not math.isfinite(amount) or amount <= 0:
                print("Amount must be a positive number greater than 0")
            else:
                return round(amount,2)
        except ValueError:
            print("Please enter a number, such as 15.99")

def get_date(prompt):
    "Ask for a date as MM-DD-YYYY. Pressing Enter uses today's date."
    while True:
        text = input(prompt).strip()
        if text == "":
            return datetime.now().strftime("%m-%d-%Y")
        try:
            return datetime.strptime(text, "%m-%d-%Y").strftime("%m-%d-%Y")
        except ValueError:
            print("Please enter a date in MM-DD-YYYY, such as 04-13-2026.")

def get_month(prompt, default=None, allow_blank=False):
    "Ask for a month as MM-YYYY. If a default is given, pressing Enter returns it. If allow_blank is True, pressing Enter returns None."
    while True:
        text = input(prompt).strip()
        if text == "" and default is not None:
            return default
        if text == "" and allow_blank:
            return None
        try:
            return datetime.strptime(text, "%m-%Y").strftime("%m-%Y")

        except ValueError:
            print("Please use the format MM-YYYY, such as 04-2026.")

def choose_category():
    "Show the numbered category list and return the category chosen."
    for number, name in enumerate(Categories, start=1):
        print(f"  {number}. {name}")
    while True:
        try:
            choice = int(input("Choose a category number: "))
            if 1 <= choice <= len(Categories):
                return Categories[choice-1]
            print(f"Please choose a number from 1 to {len(Categories)}.")
        except ValueError:
            print("Please enter a whole number.")

def get_percent():
    "Ask for a cut-back percent from the allowed choices (10,25,50)."
    options = ",".join(str(p) for p in Cut_back_percents)
    while True:
        try:
            percent = int(input(f"Cut back by what percent?({options}): "))
            if percent in Cut_back_percents:
                return percent
            print(f"Please choose one of: {options}.")
        except ValueError:
            print("Please enter a whole number.")

def default_months():
    "Return (this_month, last_month) as MM-YYYY strings based on today."
    today = datetime.now()
    this_month = today.strftime("%m-%Y")
    year, month = today.year, today.month - 1
    if month == 0:
        year, month = year - 1, 12
    return this_month, f"{month:02d}-{year}"

def ask_months(this_default, last_default):
    "Ask for the two months to compare. Enter accepts the defaults."
    this_month = get_month(f"This month (MM-YYYY) [{this_default}]: ", this_default)
    last_month = get_month(f"Last month (MM-YYYY) [{last_default}]: ", last_default)
    return this_month, last_month

def add_expense(expenses):
    "Ask for the details of one purchase, add it to the list, and return it."
    print("\n--- Add an expense ---")
    date = get_date("Date (MM-DD-YYYY, Enter for today): ")
    amount = get_amount("Amount: $")
    category = choose_category()
    note = input("Note (optional): ").strip()
    expense = {"date": date, "amount": amount, "category": category, "note": note}
    expenses.append(expense)
    print(f"Added: {category}, ${amount:.2f} on {date}.")
    return expense

def view_expenses(expenses, month=None):
    "Print the expenses, numbered. If month(MM-YYYY) is given, only show expenses from that month. Numbers always match the full list so they can be used with delete_expense.()"
    shown = 0
    for number, expense in enumerate(expenses, start=1):
        if month is None or month_of(expense["date"]) == month:
            print(f"{number}. {expense['date']}  ${expense['amount']:>8,.2f}  "
                  f"{expense['category']:<16} {expense['note']}")
            shown += 1
    if shown == 0:
        print("No expenses to show.")

def delete_expense(expenses):
    "Show the expenses, let the user pick one by number, and remove it."
    if not expenses:
        print("There are no expenses to delete.")
        return None
    print("\n--- Delete an expense ---")
    view_expenses(expenses)
    while True:
        text = input("Number to delete (or press Enter to cancel): ").strip()
        if text == "":
            print("Nothing was deleted.")
            return None
        try:
            number = int(text)
            if 1 <= number <= len(expenses):
                removed = expenses.pop(number - 1)
                print(f"Deleted: {removed['date']} {removed['category']} "
                      f"${removed['amount']:,.2f}.")
                return removed
            print(f"Please choose a number from 1 to {len(expenses)}.")
        except ValueError:
            print("Please enter a whole number.")

def get_category_totals(expenses, month, show = True):
    "Add up spending by category for one month (MM-YYYY). Returns a dictionary of {category: total}. Prints it unless show = False."
    totals = {category: 0 for category in Categories}
    for expense in expenses:
        if month_of(expense["date"]) == month:
            category = expense["category"]
            totals[category] = totals.get(category,0) + expense["amount"]
    if show:
        print(f"\nSpending by category for {month}:")
        for category, total in totals.items():
            print(f"  {category:<16} ${total:>9,.2f}")
        print(f"  {'Total':<16} ${sum(totals.values()):>9,.2f}")
    return totals

def compare_months(expenses, this_month, last_month, show=True):
    "Compare two months and measure how much the user trimmed. Returns (changes, total_saved). Changes is {category: dollars saved, where a positive number means that the user spent less this month."
    this_totals = get_category_totals(expenses, this_month, show=False)
    last_totals = get_category_totals(expenses, last_month, show=False)
    changes = {}
    for category in this_totals:
        changes[category] = last_totals.get(category, 0) - this_totals[category]
    total_saved = sum(changes.values())
    if show:
        print(f"\n{last_month} vs {this_month}:")
        for category, saved in changes.items():
            if saved >= 0:
                result = f"saved ${saved:,.2f}"
            else:
                result = f"spent ${-saved:,.2f} more"
            print(f"  {category:<16} ${last_totals.get(category, 0):>8,.2f} -> "
                  f"${this_totals[category]:>8,.2f}  ({result})")
        if total_saved >= 0:
            print(f"Total trimmed: ${total_saved:,.2f}")
        else:
            print(f"Total spent ${-total_saved:,.2f} more than last month.")
    return changes, total_saved

def preview_cut_back(expenses, month, category, percent):
    "Show and return how much would be saved by cutting a category by percent."
    totals = get_category_totals(expenses, month, show=False)
    total = totals.get(category, 0)
    savings = total * percent / 100
    print(f"\n{category} in {month}: ${total:,.2f}")
    print(f"Cutting back {percent}% would save ${savings:,.2f}.")
    return savings

def set_goal():
    "Ask for a reward goal and return it as a dictionary."
    print("\n--- Set a ReFund goal ---")
    while True:
        name = input("What are you saving for (dinner, massage, trip....)? ").strip()
        if name:
            break
        print("Please enter a name for your goal.")
    target = get_amount("Target amount: $")
    goal = {"name": name, "target": target}
    print(f"Goal set: {name}, ${target:,.2f}")
    return goal

def show_goal_progress(goal, total_saved):
    "Print a text progress bar the goal using the amount saved."
    if not goal:
        print("You have not set a goal yet. Choose 'Set a ReFund goal' from the menu.")
        return
    saved = max(total_saved,0)
    fraction = min(saved/goal["target"],1)
    filled = int(fraction * Bar_Width)
    bar = "#" * filled + "-" * (Bar_Width - filled)
    print(f"\nGoal: {goal['name']}")
    print(f"[{bar}] {fraction * 100:.0f}%")
    print(f"${saved:,.2f} saved of ${goal['target']:,.2f}")
    if saved >= goal["target"]:
        print("You did it! Time to ReFund yourself!")

def monthly_summary(expenses, goal, this_month, last_month):
    "Optional: Print a one-screen recap of totals, savings, and goal progress."
    print("\n==== ReFund Monthly Summary ====")
    get_category_totals(expenses, this_month)
    _, total_saved = compare_months(expenses, this_month, last_month)
    show_goal_progress(goal, total_saved)
    print("====")

def save_data(expenses, goal):
    "Write the expenses and the goal to their CSV files."
    with open(Expenses_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames = Expense_Fields)
        writer.writeheader()
        writer.writerows(expenses)
    with open(Goal_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames = Goal_Fields)
        writer.writeheader()
        if goal:
            writer.writerow(goal)

def load_data():
    "Read the CSV files and return (expenses, goal). A missing file just means a first run, so we start empty. CSV returns everything as text, so amounts are converted back to floats here."
    expenses = []
    goal = {}
    try:
        with open(Expenses_file, newline="") as file:
            for row in csv.DictReader(file):
                try:
                    expenses.append({"date": row["date"], "amount": float(row["amount"]), "category": row["category"], "note": row["note"]})
                except (ValueError, KeyError, TypeError):
                    print("Skipped a damaged row in expenses.csv.")
    except FileNotFoundError:
        pass
    try:
        with open(Goal_file, newline="") as file:
            for row in csv.DictReader(file):
                try:
                    goal = {"name": row["name"], "target": float(row["target"])}
                except (ValueError, KeyError, TypeError):
                    print("Skipped a damaged row in goal.csv.")
                break
    except FileNotFoundError:
        pass
    return expenses, goal

def print_menu():
    "Print the main menu."
    print("\n=== ReFund ===")
    print("1. Add an expense")
    print("2. View expenses")
    print("3. See spending by category")
    print("4. Compare two months")
    print("5. Preview a cut-back")
    print("6. Set a ReFund goal")
    print("7. Show goals progress")
    print("8. Delete an expense")
    print("9. Monthly summary")
    print("0. Save and Quit")

def main():
    "Load saved data, then run the menu until the user quits."
    expenses, goal = load_data()
    this_default, last_default = default_months()
    print("Welcome to ReFund: See it, Trim it, and Refund it!")

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_expense(expenses)
            save_data(expenses, goal)
        elif choice == "2":
            month = get_month("Month to view (MM-YYYY, Enter for all): ", allow_blank=True)
            print()
            view_expenses(expenses, month)
        elif choice == "3":
            month = get_month(f"Month (MM-YYYY) [{this_default}]: ", this_default)
            get_category_totals(expenses, month)
        elif choice == "4":
            this_month, last_month = ask_months(this_default, last_default)
            compare_months(expenses, this_month, last_month)
        elif choice == "5":
            month = get_month(f"Month (MM-YYYY) [{last_default}]: ", last_default)
            category = choose_category()
            percent = get_percent()
            preview_cut_back(expenses, month, category, percent)
        elif choice == "6":
            goal = set_goal()
            save_data(expenses, goal)
        elif choice == "7":
            this_month, last_month =ask_months(this_default, last_default)
            _, total_saved = compare_months(expenses, this_month, last_month, show=False)
            show_goal_progress(goal, total_saved)
        elif choice == "8":
            delete_expense(expenses)
            save_data(expenses, goal)
        elif choice == "9":
            this_month, last_month = ask_months(this_default, last_default)
            monthly_summary(expenses, goal, this_month, last_month)
        elif choice == "0":
            save_data(expenses, goal)
            print("Your data is saved. Goodbye!")
            break
        else:
            print("Please choose a number from the menu.")

if __name__ == "__main__":
    main()