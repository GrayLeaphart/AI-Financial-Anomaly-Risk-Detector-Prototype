import pandas as pd

def prepare_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Selects and returns the numerical features
    that will be used by the anomaly detection model.
    """
    return df[[
        "amount",
        "hour",
        "day_of_week",
        "merchant_freq"
    ]]
