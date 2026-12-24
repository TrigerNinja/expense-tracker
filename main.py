expense_List = []

def main():
    while True:
        choice()
        num = input().strip()

        if num=="1":
            expense_List.append(add_expense())
            print("add")
        elif num=="2":
            view_expense()
            print("View")
        elif num=="3":
            break

# completed
def choice():
    print("--Expense Tracker--")
    print("1. Add")
    print("2. View")
    print("3. Quit")
    print("Please select your choice:", end='')

# completed
def view_expense():
    totalExpenses = 0
    for viewItems in expense_List:
        print()
        print(f"Amount: \t{viewItems['Amount']:.2f}")
        print(f"Category: \t{viewItems['Category']}")
        print(f"Description: \t{viewItems['Description']}")
        totalExpenses = totalExpenses + viewItems['Amount']
    print()
    print(f"Total Expenses: {totalExpenses}")

# completed
def add_expense():
    a = float(input("Enter amount: "))
    b = input("Enter category: ").strip()
    c = input("Enter description: ").strip()

    return {"Amount": a, "Category": b, "Description": c}



# The Main Output Is Here!
main()