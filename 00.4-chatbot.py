
print("Health Check System")

# Patient details
name = input("Enter your name: ").strip()
if not name:
    print("Please enter a name.")
    raise SystemExit(1)

# Symptoms
answers = {}
for symptom in ("fever", "cough", "headache"):
    while True:
        answer = input(f"Do you have {symptom}? (yes/no): ").strip().casefold()
        if answer in {"yes", "no"}:
            answers[symptom] = answer
            break
        print("Please answer yes or no.")

fever = answers["fever"]
cough = answers["cough"]
headache = answers["headache"]

# Patient report
print("\nHealth Report")
print("Name:", name)
print("Fever:", fever)
print("Cough:", cough)
print("Headache:", headache)

# Health advice
if fever == "yes" and cough == "yes":
    print("Please see a doctor.")

elif headache == "yes":
    print("Please take rest.")

elif fever == "yes":
    print("Please see a doctor.")

elif cough == "yes":
    print("Please watch your health.")
    
else:
    print("No signs found.")

print("Thank you!")
