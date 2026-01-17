from flask import Flask, jsonify, render_template
import pandas as pd
import pickle
from database import db
from model.transaction import Transaction
from services.feature_engineering import prepare_features
from services.risk_scoring import calculate_risk

app = Flask(__name__)

# The Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///financial_risk.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# Load the ML model
with open("model/anomaly_model.pkl", "rb") as f:
    model = pickle.load(f)

# Loads the dataset
df = pd.read_csv("data/transactions.csv")

@app.route("/")
def home():
    return render_template("dashboard.html")

@app.route("/api/anomalies")
def anomalies():

    # Clears old records
    Transaction.query.delete()
    db.session.commit()

    features = prepare_features(df)
    anomaly_scores = model.decision_function(features)
    mean_amount = df["amount"].mean()

    records = []

    for i, row in df.iterrows():
        risk = calculate_risk(
            anomaly_scores[i],
            row["amount"],
            mean_amount
        )

        tx = Transaction(
            amount=row["amount"],
            hour=row["hour"],
            anomaly_score=anomaly_scores[i],
            risk_score=risk,
            is_anomaly=anomaly_scores[i] < -0.05
        )

        db.session.add(tx)
        records.append(tx)

    db.session.commit()

    return jsonify([tx.to_dict() for tx in records])

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
