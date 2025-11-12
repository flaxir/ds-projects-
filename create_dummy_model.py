"""
Create a dummy XGBoost model for demonstration purposes
"""

import os
import pickle
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_classification
import xgboost as xgb

# Create model directory if it doesn't exist
os.makedirs('model', exist_ok=True)

# Generate synthetic data that mimics sepsis prediction features
print("Generating synthetic training data...")

# Features matching the app
FEATURES = [
    'heart_rate', 'sysbp', 'diabp', 'spo2', 'temp', 'resp_rate',
    'glucose', 'wbc', 'creatinine', 'lactate', 'platelets', 'bun'
]

# Generate synthetic dataset
X, y = make_classification(
    n_samples=1000,
    n_features=len(FEATURES),
    n_informative=8,
    n_redundant=2,
    n_clusters_per_class=1,
    weights=[0.85, 0.15],  # Imbalanced like real sepsis data
    random_state=42
)

# Convert to DataFrame with realistic feature ranges
df = pd.DataFrame(X, columns=FEATURES)

# Scale features to realistic medical ranges
df['heart_rate'] = np.clip(df['heart_rate'] * 20 + 80, 40, 180)
df['sysbp'] = np.clip(df['sysbp'] * 30 + 120, 70, 220)
df['diabp'] = np.clip(df['diabp'] * 15 + 70, 40, 120)
df['spo2'] = np.clip(df['spo2'] * 5 + 95, 85, 100)
df['temp'] = np.clip(df['temp'] * 2 + 37, 35, 42)
df['resp_rate'] = np.clip(df['resp_rate'] * 5 + 18, 10, 40)
df['glucose'] = np.clip(df['glucose'] * 50 + 100, 50, 400)
df['wbc'] = np.clip(df['wbc'] * 5 + 8, 2, 25)
df['creatinine'] = np.clip(df['creatinine'] * 2 + 1, 0.5, 8)
df['lactate'] = np.clip(df['lactate'] * 3 + 1.5, 0.5, 10)
df['platelets'] = np.clip(df['platelets'] * 100 + 250, 50, 500)
df['bun'] = np.clip(df['bun'] * 20 + 15, 5, 100)

# Split the data
X_train, X_test, y_train, y_test = train_test_split(df, y, test_size=0.2, random_state=42)

print("Training XGBoost model...")

# Train XGBoost model
model = xgb.XGBClassifier(
    n_estimators=100,
    max_depth=6,
    learning_rate=0.1,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate model
train_score = model.score(X_train, y_train)
test_score = model.score(X_test, y_test)

print(f"Training accuracy: {train_score:.3f}")
print(f"Test accuracy: {test_score:.3f}")

# Save the model
model_path = 'model/sepsis_model.pkl'
with open(model_path, 'wb') as f:
    pickle.dump(model, f)

print(f"Model saved to {model_path}")

# Create sample data file
sample_data = X_test.head(5).copy()
sample_data['patient_id'] = range(1001, 1006)
sample_data = sample_data[['patient_id'] + FEATURES]

sample_data.to_csv('sample_data.csv', index=False)
print("Sample data saved to sample_data.csv")

print("\nModel creation complete!")
print("You can now run the Flask app with: python app_new.py")