import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
data = pd.read_csv("fitness.csv")

# Features and target
X = data[['Age', 'WorkoutDays', 'MissedWorkouts', 'SleepHours', 'WaterIntake']]
y = data['Prediction']

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X, y)

# Save model
joblib.dump(model, "model.pkl")

print("Model trained successfully!")