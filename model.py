import pandas as pd
from sklearn.ensemble import IsolationForest

def explain_alert(row):

    if row["heart_rate"] > 120:
        return "High Heart Rate"

    elif row["temperature"] > 39:
        return "High Temperature"

    elif row["spo2"] < 90:
        return "Low Oxygen Level"

    else:
        return "Normal"


def detect_anomaly():

    data = pd.read_csv("data.csv")

    features = data[["heart_rate", "temperature", "spo2"]]

    model = IsolationForest(contamination=0.2)

    # Predict anomalies
    data["anomaly"] = model.fit_predict(features)

    # ADD THIS LINE HERE
    data["alert_reason"] = data.apply(explain_alert, axis=1)

    anomalies = data[data["anomaly"] == -1]

    return data, anomalies