"""
Stores financial transactions and AI risk outputs.
"""

from database import db

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    hour = db.Column(db.Integer, nullable=False)
    anomaly_score = db.Column(db.Float)
    risk_score = db.Column(db.Integer)
    is_anomaly = db.Column(db.Boolean)

    def to_dict(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "hour": self.hour,
            "anomaly_score": self.anomaly_score,
            "risk_score": self.risk_score,
            "is_anomaly": self.is_anomaly
        }
