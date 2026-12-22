customers = [
    ["Amit",500],
    ["Neha",1500],
    ["Raj",300],
    ["Priya",2000]
]
print("\nCUSTOMER RECORDS")
for customer in customers:
    print("Name:",customer[0])
    print("Shopping Amount:",customer[1])
    print("----------------")

print("\nENTER NEW CUSTOMER DETAILS")
name = input("Enter Customer Name:")
amount = int(input("Enter Shopping Amount:"))

if amount>= 1000:
    prediction = "likely to purchase"
else:
    prediction = "Less likely to purchase"

print("\nCUSTOMER PURCHASE REPORT")
print("customer Name:",name)
print("Shopping Amount:",amount)
print("Purchase Prediction:",prediction)