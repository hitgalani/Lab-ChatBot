"""A small text chatbot exercise using only Python's standard library."""

print("Bot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").strip().casefold()

    if user in {"hello", "hi", "hey"}:
        print("Bot: Hi there!")
    elif user == "how are you":
        print("Bot: I am fine, thanks!")
    elif user in {"bye", "goodbye", "exit", "quit"}:
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I did not understand.")