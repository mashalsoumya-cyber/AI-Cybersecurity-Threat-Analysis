import pandas as pd
import os

def detect_threats(X_test, y_test, results):
    rf_model = results['random_forest']['model']
    iso_model = results['isolation_forest']['model']
    predictions = rf_model.predict(X_test)
    iso_preds = iso_model.predict(X_test)
    alerts = []
    for i in range(len(X_test)):
        rf_class = predictions[i]
        is_anomaly = iso_preds[i] == -1
        threat_level = "NORMAL"
        if rf_class != 0:
            threat_level = "ATTACK"
        if is_anomaly and rf_class != 0:
            threat_level = "HIGH THREAT"
        if threat_level != "NORMAL":
            alerts.append({
                "sample_id": i,
                "true_label": y_test.iloc[i],
                "predicted_label": rf_class,
                "anomaly_detected": is_anomaly,
                "threat_level": threat_level
            })
    alert_df = pd.DataFrame(alerts)
    print(f"\n{'='*50}")
    print("       THREAT DETECTION REPORT")
    print(f"{'='*50}")
    print(f"  Total samples   : {len(X_test)}")
    print(f"  Threats found   : {len(alert_df)}")
    print(f"  HIGH THREAT     : {len(alert_df[alert_df['threat_level']=='HIGH THREAT'])}")
    print(f"{'='*50}")
    os.makedirs("outputs", exist_ok=True)
    alert_df.to_csv("outputs/threat_report.csv", index=False)
    print("[INFO] Saved: outputs/threat_report.csv")
    return alert_df