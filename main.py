from expense_classes import Expense


expense_List = []

def main():
    while True:
        choice()
        num = input().strip()

        if num=="1":
            expense_List.append(add_expense())
        elif num=="2":
            view_expense()
        elif num=="3":
            break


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



# The Main Output Is Here!
main()