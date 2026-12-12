print("Welcome! I am your Python Bot.")

name = input("Bot: What is your name? ")
print(f"Bot: Hello {name}!")

while True:
    age = input("Bot: How old are you? ").strip()
    try:
        age_years = int(age)
    except ValueError:
        print("Bot: Please enter your age as a whole number.")
        continue
    if age_years < 0:
        print("Bot: Age cannot be negative.")
        continue
    print(f"Bot: You are {age_years} years old.")
    break

city = input("Bot: Where do you live? ")
print(f"Bot: You live in {city}.")

print("Bot: Nice to meet you!")