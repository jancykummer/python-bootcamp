total = 10
running = True

while running:
    command = input("Provide command: ")

    if command == "add":
        number = int(input("Provide number: "))
        total = total + number
        print(total)

    if command == "sub":
        number = int(input("Provide number: "))
        total = total + number
        print(total)

    elif command == "exit":
        running = False
