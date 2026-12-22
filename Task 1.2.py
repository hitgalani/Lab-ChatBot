# Load CSV Dataset & Display Graph (Pandas + Matplotlib)
import pandas as pd
import matplotlib.pyplot as plt

# Create a sample CSV dataset
data = {
    "Product": ["Laptop", "Phone", "Tablet", "Headphones", "Monitor"],
    "Sales": [150, 300, 120, 250, 180]
}
df = pd.DataFrame(data)
df.to_csv("sales_data.csv", index=False)

# Load CSV dataset
loaded_df = pd.read_csv("sales_data.csv")
print(loaded_df)

# Display bar graph
plt.bar(loaded_df["Product"], loaded_df["Sales"], color="skyblue")
plt.title("Product Sales Chart")
plt.xlabel("Product")
plt.ylabel("Units Sold")
plt.show()
