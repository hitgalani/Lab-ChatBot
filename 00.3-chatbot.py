
print("Welcome to Customer Purchase ChatBot!")

customers = [
    ["Amit", 500],
    ["Jay", 400],
    ["Ram", 600]
]

while True:

    print("\n----------- MENU -----------")
    print("1. Add New Customer")
    print("2. Show All Customers")
    print("3. Exit")

    choice = input("Enter your choice: ").strip().lower()

    if choice == "1":

        name = input("Enter customer name: ").strip()

        if not name or name.casefold() == "next":
            print("Bot: Please enter a customer name!")
            continue

        amount_text = input("Enter shopping amount: ").strip()
        try:
            amount = int(amount_text)
        except ValueError:
            print("Bot: Please enter a whole-number amount.")
            continue
        if amount < 0:
            print("Bot: Shopping amount cannot be negative.")
            continue

        customers.append([name, amount])

        print("Bot: New Customer Added Successfully!")

    elif choice == "2":

        print("\n------ CUSTOMER DETAILS ------")

        for customer in customers:
            print("Customer:", customer[0])
            print("Shopping Amount: Rs.", customer[1])
            print("----------------------")

    elif choice in ["3", "exit", "bye"]:

        print("Thank you for using Customer Purchase ChatBot!")
        print("Goodbye!")
        break

    else:
        print("Bot: Invalid choice! Please try again.")
