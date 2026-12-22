#  Train a Simple ML Model (Scikit-Learn)
from sklearn.linear_model import LinearRegression
import numpy as np

# Training data: Study hours vs Exam score
hours = np.array([[1], [2], [3], [4], [5]])
scores = np.array([40, 50, 65, 75, 90])

# Create and train model
model = LinearRegression()
model.fit(hours, scores)

# Predict score for 6 hours of study
prediction = model.predict([[6]])
print("Predicted Score for 6 study hours:", round(prediction[0], 2))
