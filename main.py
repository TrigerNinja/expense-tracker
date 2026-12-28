import json
import os

from expense_classes import Expense

expense_List = []

def main():
    ReadFile()
    while True:
        choice()
        num = input().strip()

        if num=="1":
            expense_List.append(add_expense())
        elif num=="2":
            view_expense()
        elif num=="3":
            WriteSaveFile()
            break

# Data Storage:

def expense_to_dictionary(j):
    return {"amount":j.amount, "category":j.category, "description":j.description, "date":j.date}

def WriteSaveFile():
    aList = []
    for i in expense_List:
        aList.append(expense_to_dictionary(i))

    with open("expensesData.json", "w") as f:
        json.dump(aList, f, indent=4)

def ReadFile():
    if os.path.exists("expensesData.json"):
        with open("expensesData.json", "r") as f:
            data = json.load(f)

            for item in data:
                s = Expense(item['amount'], item['category'], item['description'], item['date'])
                expense_List.append(s)

# Other Programs:

def choice():
    print("--Expense Tracker--")
    print("1. Add")
    print("2. View")
    print("3. Quit")
    print("Please select your choice:", end='')

def view_expense():
    totalExpenses = 0
    for view in expense_List:
        print("___________________________________")
        print(f"Amount: \t{view.amount:.2f}")
        print(f"Category: \t{view.category}")
        print(f"Description: \t{view.description}")
        print(f"Date: \t\t{view.date}")
        totalExpenses = totalExpenses + view.amount

    print()
    print(f"Total Expenses: {totalExpenses:.2f}")

def add_expense():
    a_amount = float(input("Enter amount: "))
    b_category = input("Enter category: ").strip()
    c_description = input("Enter description: ").strip()
    d_date = input("Enter date: ").strip()

    return Expense(a_amount, b_category, c_description, d_date)


# The program runs here!
main()