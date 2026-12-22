print("HEALTHCARE DISEASE DIAGNOSIS SYSTEM")

name = input("Enter patient Name: ")
print("\nENTER YOUR SYMPTOMS")
fever = input("Do you have fever?(yes/no): ").lower()
cough = input("Do you have cough?(yes/no): ").lower()
headache = input("Do you have headache?(yes/no): ").lower()

#display patient report
print("\nPATIENT HEALTH REPORT")
print("Patient Name:",name)
print("Fever:",fever)
print("Cough:",cough)
print("Headache:",headache)

#BASIC SYMPTOMS-BASED SUGGESTION
print("\nHEALTH SUGGESTION")
if fever =="yes" and cough =="yes":
    print("please consult a doctor.")
elif headache == "yes":
    print("Seek medical advice if symptons continue.")
elif fever == "yes":
    print("Please monitor your symptons and seek medical advice.")
elif cough == "yes":
    print("Please monitor your symptons.")
else:
    print("No selected dympyons reported.")
print("\nThank you!")


