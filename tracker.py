# Expense Tracker: Installment 7: Remembers and Never Crashes
# Author: Saja, Vince Stanley P.
# Description: Finished expense tracker - functions, records, saves to expenses.csv.
#python tracker.py


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your おかね goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Say goodbye and print the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Saja, Vince Stanley P.  |  Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax for a subtotal and a tax percent."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size message for one expense."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def ask_number(prompt):
    """Ask until the user types a number and return it as a float."""
    while True:
        try:
            return float(input(prompt).strip().replace(",", ""))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Read expenses.csv and return the list of expense records."""
    expenses = []
    try:
        file = open("expenses.csv", "r")
    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses
    for line in file:
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        if len(parts) != 3:
            continue
        try:
            amount = float(parts[1])
        except ValueError:
            continue
        expenses.append({"item": parts[0], "amount": amount, "category": parts[2]})
    file.close()
    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with every expense in the list."""
    file = open("expenses.csv", "w")
    for record in expenses:
        file.write(f"{record['item']},{record['amount']},{record['category']}\n")
    file.close()


def add_expense(expenses):
    """Ask for one expense, add it to the list, and save the file."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for record in expenses:
        print(f"  {number}. {record['item']} ({record['category']}):\t${record['amount']:.2f}")
        number = number + 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    count = len(expenses)
    subtotal = 0.0
    for record in expenses:
        subtotal = subtotal + record["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax
    over_budget = grand_total > budget
    left = budget - grand_total
    tax_label = f"Tax ({tax_percent}%):"
    print(f"  {'Expenses:':<14}{count}")
    print(f"  {'Subtotal:':<14}${subtotal:.2f}")
    print(f"  {tax_label:<14}${tax:.2f}")
    print(f"  {'Grand total:':<14}${grand_total:.2f}")
    if over_budget:
        print(f"  Over budget by ${grand_total - budget:.2f}!")
    elif grand_total > budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the whole tracker."""
    print_banner()
    expenses = load_expenses()

    name = input("\nWhat's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"\nWelcome, {name}!")

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()