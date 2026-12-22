
print("Health Check System")

# Patient details
name = input("Enter your name: ")

# Symptoms
fever = input("Do you have fever? (yes/no): ")
cough = input("Do you have cough? (yes/no): ")
headache = input("Do you have headache? (yes/no): ")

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
