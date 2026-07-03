while True:

    print("\n========== Expense Tracker ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        category = input("Enter Category: ")
        amount = input("Enter Amount: ")

        file = open("expenses.txt", "a")
        file.write(category + "," + amount + "\n")
        file.close()

        print("Expense Saved Successfully!")

    elif choice == "2":

        file = open("expenses.txt", "r")
        data = file.read()
        print("\nExpenses:")
        print(data)
        file.close()

    elif choice == "3":

        file = open("expenses.txt", "r")

        total = 0

        for line in file:
            data = line.strip().split(",")
            total = total + int(data[1])

        file.close()

        print("Total Expense =", total)

        file = open("total.txt", "a")

        file.write("Total Expense = " + str(total) + "\n")

        file.close()

        print("Total saved successfully!")

    elif choice == "4":

        print("Thank You!")
        break

    else:

        print("Invalid Choice")