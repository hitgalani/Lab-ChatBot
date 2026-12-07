<img src="assets/banner.svg" alt="Lab-ChatBot banner" width="100%">

# Chatbot Lab

A beginner-friendly repo to learn how to build a chatbot from scratch in Python.

We start with the basics: `print`, `input`, `if / elif / else`, and loops. Then we move step by step to libraries like NLTK.

This repo will be updated for the next 2 months. New lessons will be added regularly.

## What You Will Learn

- How a chatbot works: input, process, output
- `print`, `input`, `if / elif / else`
- `for` loop and `while` loop
- Functions, lists, and dictionaries
- Cleaning text (lowercase, removing punctuation)
- Building a chatbot with NLTK
- A simple machine learning chatbot (advanced)

## Getting Started

Clone the repo:

```bash
git clone https://github.com/hitgalani/Lab-ChatBot.git
cd Lab-ChatBot
```

## Example: First Chatbot

```python
print("Bot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user in ("hello", "hi"):
        print("Bot: Hi there!")
    elif user == "how are you":
        print("Bot: I am fine, thanks!")
    elif user == "bye":
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I did not understand.")
```

## Contributing

1. Fork the repo
2. Create a new branch
3. Add your lesson or chatbot idea
4. Open a pull request

Beginners are welcome.

## Support

If this repo helps you, please give it a star and share it with friends.