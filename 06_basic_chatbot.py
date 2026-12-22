print("Bot: Hello! Type 'bye' to exit.")

while True:
    # Get user input and convert it to lowercase for easier comparison
    user = input("You: ").lower()

    if user == "hi" or user == "hello":
        print("Bot: Hi there!")

    elif user == "how are you":
        print("Bot: I am fine, thanks!")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I did not understand.")
