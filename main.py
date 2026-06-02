import numpy as np
from sklearn.linear_model import LinearRegression

# Data: X = Padhai ke ghante, y = Marks
X = np.array([[1], [2], [3], [4]])
y = np.array([10, 20, 30, 40])

# AI Model ko train karna
model = LinearRegression()
model.fit(X, y)

# Prediction: Agar koi 5 ghante padhe, toh kitne marks aayenge?
prediction = model.predict([[5]])
print("")
print(f"🤖 AI ka prediction (5 ghante ke liye): {prediction[0]} marks!")