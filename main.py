def main():
    while True:
        choice()
        a = input()

        if a=="1":
            print("add")
        elif a=="2":
            print("View")
        elif a=="3":
            break

def choice():
    print("--Expense Tracker--")
    print("1. Add")
    print("2. View")
    print("3. Quit")
    print("Please select your choice:", end='')

main()