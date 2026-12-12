history = []

while True:
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus (%)")
    print("6. Power (**)")
    print("7. Floor Division (//)")
    print("8. View Calculation History")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 9:
        print("Thank you!")
        break

    elif choice == 8:
        print("\n--- Calculation History ---")
        if not history:
            print("No calculations yet.")
        else:
            for idx, entry in enumerate(history, start=1):
                print(f"{idx}. {entry}")

    elif 1 <= choice <= 7:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == 1:
            result = a + b
            record = f"{a} + {b} = {result}"
            print("Result:", result)
            history.append(record)

        elif choice == 2:
            result = a - b
            record = f"{a} - {b} = {result}"
            print("Result:", result)
            history.append(record)

        elif choice == 3:
            result = a * b
            record = f"{a} * {b} = {result}"
            print("Result:", result)
            history.append(record)

        elif choice == 4:
            if b != 0:
                result = a / b
                record = f"{a} / {b} = {result}"
                print("Result:", result)
                history.append(record)
            else:
                print("Cannot divide by zero")

        elif choice == 5:
            if b != 0:
                result = a % b
                record = f"{a} % {b} = {result}"
                print("Result:", result)
                history.append(record)
            else:
                print("Cannot perform modulus by zero")

        elif choice == 6:
            result = a**b
            record = f"{a} ** {b} = {result}"
            print("Result:", result)
            history.append(record)

        elif choice == 7:
            if b != 0:
                result = a // b
                record = f"{a} // {b} = {result}"
                print("Result:", result)
                history.append(record)
            else:
                print("Cannot perform floor division by zero")

    else:
        print("Invalid choice")
