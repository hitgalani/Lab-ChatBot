print("Welcome! I am your Python Bot.")

while True:
    user = input("You: ").strip().lower()

    if user == "hello":
        print("Bot: Hello! How can I help you?")

    elif user == "hi":
        print("Bot: Hi! Nice to meet you!")

    elif user == "how are you":
        print("Bot: I'm fine! How are you?")

    elif user == "what is your name":
        print("Bot: I'm Python ChatBot!")

    elif user in ["bye", "goodbye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day!")
        break

    else:
        print("Bot: Sorry, I didn't understand. Please try again!")
