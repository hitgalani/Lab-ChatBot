print("AI Bot: Hello! I am a simple chatbot. Type 'bye' to exit.")

while True:
    # Get input from the user and convert to lowercase
    user_input = input("You: ").lower()

    # Conditions to reply to the user
    if "hello" in user_input or "hi" in user_input:
        print("AI Bot: Hi there! How can I help you today?")

    elif "how are you" in user_input:
        print("AI Bot: I'm just code, so I'm always doing great! How about you?")

    elif "name" in user_input:
        print("AI Bot: I am a simple Python AI Bot.")

    elif "weather" in user_input:
        print("AI Bot: I can't check the weather yet, but I hope it's nice outside!")

    elif "bye" in user_input or "exit" in user_input:
        print("AI Bot: Goodbye! Have a great day!")
        break  # Stops the loop and ends the program

    else:
        print("AI Bot: Sorry, I don't understand that yet. Try asking something else.")
