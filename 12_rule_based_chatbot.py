def run_rule_based_chatbot():
    print("Bot: Hello! Welcome.")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hello! How are you?")

        elif user == "name":
            print("Bot: I am Python Chatbot.")

        elif user == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

run_rule_based_chatbot()