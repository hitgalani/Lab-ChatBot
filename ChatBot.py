print("welcome to college enquiry chatbot")
print("type 'bye' to exit")

while True:
    user=input("You: ").lower()

    if user =="hello":
        print("Bot: Hello! welcome to our college.")
    elif user =="How are you":
        print("Bot: Iam fine. How can I help you?")
    elif user =="admission":
        print("Bot: Admission are open for BCA.")
    elif user =="fees":
        print("Bot: please contact the college office for fees.")
    elif user =="bye":
        print("Bot: Thank You. Goodbye!")
        break

    else:
        print("Bot: Sorry,I don't understand.")
