"""Week 1  weeken build: CLI expense splitter."""

import json
from pathlib import Path

MENU = {"1": "Add Expense", "2": "Show expenses", "3": "Settle Up", "4": "Quit"}
DATA_FILE = Path("expense.json")

def save_data(members, expenses):
    """Write the group and it's expenses to DATA_FILE as JSON."""
    data = {
            "members": members,
            "expenses": [
                {"payer" : p, "description": d, "amount": a} for p, d, a in expenses
            ],
        }
    DATA_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {len(expenses)} expense(s) to {DATA_FILE}")

def money(amount):
    """Format a number as a rupee. e.g. ₹1,234.00."""
    return f"₹{amount:,.2f}"

def read_members():
    while True:
        raw = input("Group members (comma-separated): ")
        members = [name.strip() for name in raw.split(",") if name.strip()]
        if len(members) >= 2:
            return members
        print("Enter at least two names.")

def add_expense(members, expenses, paid):
    payer = input("Payer: ").strip()
    if payer not in members:
        print(f"Unkown payer. Choose from {', '.join(members)}")
        return
    description = input("Description: ").strip() or "(no description)"
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Amount must be a number.")
        return
    if amount <= 0:
        print("Amount must be positive.")
        return
    expenses.append((payer, description, amount))
    paid[payer] += amount
    print(f"Added: {payer} paid {money(amount)} for {description}")


def show_expenses(expenses):
    if not expenses:
        print("no expenses yet.")
        return
    for i, (payer, description, amount) in enumerate(expenses, start=1):
        print(f"{i}. {payer:<10}{description:<20}{money(amount):>12}")

def settle_up(members, paid):
    total = sum(paid.values())
    if total == 0:
        print("Nothing to settle")
        return
    share = total/len(members)
    print(f"Total: {money(total)} Share each: {money(share)}\n")

    balances = {m: paid[m]-share for m in members}
    print("Balances")
    for name, balance in balances.items():
        print(f"{name:<8}{balance:+12,.2f}")

    creditors = [[n,b] for n,b in balances.items() if b > 0.01]
    debtors = [[n,-b] for n,b in balances.items() if b < -0.01]

    creditors.sort(key=lambda pair: pair[1], reverse=True)
    debtors.sort(key=lambda pair: pair[1], reverse=True)

    print("\nTransfers")
    i = j = 0
    while i < len(debtors) and j < len(creditors):
        debtor, owes = debtors[i]
        creditor, owed = creditors[j]
        amount = min(owes, owed)
        print(f"{debtor} pays {creditor} {money(amount)}")

        debtors[i][1] -= amount
        creditors[j][1] -= amount

        if debtors[i][1] < 0.01:
            i += 1
        if creditors[j][1] < 0.01:
            j += 1

def main():
    members = read_members()
    expenses = [] # list of tuple(payer, description, amount)
    paid = {m: 0.0 for m in members} #everyone start with 0.0 paid amount

    while True:
        print()
        for key, label in MENU.items():
            print(f"{key}. {label}")
        choice = input("Choose : ").strip()

        if choice == "1":
            add_expense(members, expenses, paid)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            settle_up(members, paid)
        elif choice == "4":
            save_data(members, expenses)
            print("Bye!")
            break
        else:
            print("Pick 1-4.")

if __name__ == "__main__":
    main()
