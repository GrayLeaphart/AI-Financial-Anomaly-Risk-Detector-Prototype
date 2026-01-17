"""
Train the Isolation Forest anomaly detection model
and save it to disk for later use.
"""
import pandas as pd
from sklearn.ensemble import IsolationForest
import pickle

from services.feature_engineering import prepare_features

# 1️ Load transaction data
df = pd.read_csv("data/transactions.csv")

# 2️ Prepare features
X = prepare_features(df)

# 3️ Initialize Isolation Forest
model = IsolationForest(
    n_estimators=200,
    contamination=0.1,   
    random_state=42
)


# 4️ Train model
model.fit(X)

# 5️ Save trained model
with open("model/anomaly_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved as 'anomaly_model.pkl'")
