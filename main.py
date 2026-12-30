import json
import os

from datetime import datetime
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
        elif num=="4":
            expense_List.clear()
            if os.path.exists("expensesData.json"):
                os.remove("expensesData.json")
                break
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
    print("4. Quit And Clear.")
    print("Please select your choice:", end='')

def view_expense():
    totalExpenses = 0
    for view in expense_List:
        print("----------------------------------------")
        print(f"Amount: \t{view.amount:.2f}")
        print(f"Category: \t{view.category}")
        print(f"Description: \t{view.description}")
        print(f"Date: \t\t{view.date}")
        totalExpenses = totalExpenses + view.amount

    print()
    print(f"Total Expenses: {totalExpenses:.2f}")

def add_expense():
    while True:
        try:
            a_amount = float(input("Enter amount: ").strip())
        except ValueError:
            print("Error: Input number only.")
            continue
        if a_amount <= 0:
            print("Negative/Zero values are not accepted.")
            continue
        
        break
    while True:
        b_category = input("Enter category: ").strip()

        if b_category.isdigit():
            print("Error: Numbers not allowed.")
            continue
        elif b_category == "":
            print("Error: No input.")
            continue
        else:
            break
    while True:
        c_description = input("Enter description: ").strip()

        if c_description.isdigit():
            print("Error: Numbers not allowed.")
            continue
        elif c_description == "":
            print("Error: No input.")
            continue
        else:
            break
    while True:
        print("Use this (31-12-2026) date format please.")
        d_date = input("Enter date: ").strip()

        try:
            datetime.strptime(d_date, "%d-%m-%Y")
        except ValueError:
            print("Error: Input is not a date or there is no input.")
            continue
        break

    return Expense(a_amount, b_category, c_description, d_date)



# The program runs here!
main()