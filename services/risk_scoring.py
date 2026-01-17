"""
Risk Scoring Module
------------------
Combines ML anomaly scores with simple heuristics
to generate a realistic risk score for transactions.
"""

def calculate_risk(anomaly_score, amount, mean_amount):
    """
    Returns a risk score from 0–100.

    Parameters:
    - anomaly_score: output from Isolation Forest (higher magnitude = more anomalous)
    - amount: transaction amount
    - mean_amount: mean of transaction amounts in the dataset
    """

    # 1️ Anomaly component 
    anomaly_component = abs(anomaly_score) * 60

    # 2️ Spending spike component 
    amount_component = 25 if amount > mean_amount * 3 else 0

    # 3️ heuristic: late-night / unusual high-value transactions
    time_component = 15 if amount > 200 else 0

    # Combine all components
    risk_score = anomaly_component + amount_component + time_component

    # Caps at 100
    return min(100, round(risk_score, 2))
