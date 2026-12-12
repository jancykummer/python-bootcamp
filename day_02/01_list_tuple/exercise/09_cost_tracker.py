def spend(expenses):
    """TODO: Add a new cost in expenses"""
    new_expense = int(input("New expense: "))

    expenses.append(new_expense)
    new_expense = int(input("New expense: "))
    expenses.append(new_expense)

def refund(expenses):
    """TODO: Remove the last cost added (if any)"""
    expenses.pop(-1)

def show(expenses):
    """TODO: Print the current list of expenses and total"""
    print(expenses)

def main():
    running = True
    current_expenses = []

    while running:
        command = input("Command: ").lower()
        if command == "spend":
            spend(current_expenses)
        elif command == "refund":
            refund(current_expenses)
        elif command == "show":
            show(current_expenses)
        elif command == "exit":
            running = False

main ()
