#  Mini-Project: Customer Purchase Prediction
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# Sample retail dataset (Age, EstimatedSalary -> Purchased: 0 = No, 1 = Yes)
retail_data = {
    "Age": [22, 25, 28, 32, 35, 40, 44, 48, 52, 58],
    "Salary": [25000, 30000, 35000, 45000, 52000, 60000, 72000, 80000, 90000, 110000],
    "Purchased": [0, 0, 1, 1, 1, 1, 0, 0, 1, 1]
}
df = pd.DataFrame(retail_data)

X = df[["Age", "Salary"]]
y = df["Purchased"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Predict for a new customer (Age: 45, Salary: 78000)
new_customer = pd.DataFrame({"Age": [45], "Salary": [78000]})
pred = model.predict(new_customer)
print("Will Customer Purchase?:", "Yes" if pred[0] == 1 else "No")
