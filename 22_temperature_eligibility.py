# Part 1: Temperature Check
temperature = 39

if temperature > 38:
    print("AI Decision: High temperature!")
    print("Suggestion: Stay inside and drink plenty of water.")
else:
    print("AI Decision: Normal temperature.")
    print("Suggestion: The weather is fine to go outside.")

# Part 2: Age and Marks Check
age = int(input("Enter your age: "))
marks = int(input("Enter your marks: "))

if age >= 18 and marks >= 50:
    print("AI Decision: You are eligible!")
else:
    print("AI Decision: You are not eligible.")
