print("Welcome to Food Suggestion ChatBot!")

while True:

    user = input("What food do you like? ").strip().casefold()

    if user == "pizza":
        print("Bot: Great! Try Cheese Pizza.")
        print("Bot: Price: Rs. 199")

    elif user == "burger":
        print("Bot: Nice! Try Cheese Burger.")
        print("Bot: Price: Rs. 99")

    elif user == "pasta":
        print("Bot: Awesome! Try White Sauce Pasta.")
        print("Bot: Price: Rs. 149")

    elif user == "sandwich":
        print("Bot: Try Grilled Sandwich.")
        print("Bot: Price: Rs. 79")

    elif user == "dosa":
        print("Bot: Great choice! Try Masala Dosa.")
        print("Bot: Price: Rs. 80")

    elif user == "biryani":
        print("Bot: Delicious! Try Hyderabadi Biryani.")
        print("Bot: Price: Rs. 180")

    elif user == "ice cream":
        print("Bot: Sweet choice! Try Chocolate Ice Cream.")
        print("Bot: Price: Rs. 60")

    elif user in ["bye", "exit", "quit"]:
        print("Bot: Thank you for visiting our Food Suggestion Chatbot!")
        print("Bot: Have a delicious day! Goodbye!")
        break

    else:
        print("Bot: Sorry! Food not available.")