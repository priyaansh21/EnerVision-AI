import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# ==========================
# Load Dataset
# ==========================

data = pd.read_csv("../dataset/energy_consumption.csv")

print("\nDataset Preview:")
print(data.head())

# ==========================
# Features and Target
# ==========================

X = data[['Day']]
y = data['Energy_Consumed']

# ==========================
# Split Dataset
# ==========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==========================
# Train Model
# ==========================

model = LinearRegression()
model.fit(X_train, y_train)

# ==========================
# Predictions
# ==========================

y_pred = model.predict(X_test)

# ==========================
# Evaluation
# ==========================

r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)

print("\n===== MODEL PERFORMANCE =====")
print(f"R2 Score: {r2:.4f}")
print(f"Mean Absolute Error: {mae:.2f}")

# ==========================
# Future Predictions
# ==========================

future_days = np.array([[31], [32], [33], [34], [35]])

future_predictions = model.predict(future_days)

print("\n===== FUTURE ENERGY PREDICTIONS =====")

for day, prediction in zip(range(31, 36), future_predictions):
    print(f"Day {day}: {prediction:.2f} units")

# ==========================
# Graph 1 - Regression Line
# ==========================

plt.figure(figsize=(8, 5))
plt.scatter(X, y, label="Actual Data")
plt.plot(X, model.predict(X), linewidth=2)

plt.title("Energy Consumption Prediction")
plt.xlabel("Day")
plt.ylabel("Energy Consumed")
plt.legend()
plt.grid(True)

plt.savefig("../prediction_graph.png")
plt.show()

# ==========================
# Graph 2 - Future Prediction
# ==========================

plt.figure(figsize=(8, 5))

plt.plot(
    range(31, 36),
    future_predictions,
    marker='o'
)

plt.title("Future Energy Consumption Forecast")
plt.xlabel("Future Days")
plt.ylabel("Predicted Energy Consumption")
plt.grid(True)

plt.savefig("../future_prediction.png")
plt.show()

print("\nGraphs saved successfully!")
print("prediction_graph.png")
print("future_prediction.png")