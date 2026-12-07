
print("Welcome to Shopping Suggestion Chatbot!")

while True:
    choice = input("\nWhat do you want to buy? ").lower()

    if choice == "shirt":
        print("You can buy a T-shirt for Rs. 500")

    elif choice == "shoes":
        print("You can buy Sneakers for Rs. 1000")

    elif choice == "mobile":
        print("You can buy a Smartphone for Rs. 10000")

    elif choice == "watch":
        print("You can buy a Watch for Rs. 1500")

    elif choice == "bye":
        print("Thank you for shopping!")
        break

    else:
        print("Sorry, product not available")