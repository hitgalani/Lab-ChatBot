from transformers import pipeline

chatbot = pipeline(
    "text-generation",
    model="gpt2"
)

while True:

    user = input("You: ")

    if user.lower() == "exit":
        break

    result = chatbot(
        user,
        max_new_tokens=50,
        do_sample=True
    )

    print("Bot:", result[0]["generated_text"])