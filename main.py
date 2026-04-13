import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from load_data import load_dataset
from preprocess import preprocess
from feature_engineering import select_top_features
from train_model import train_all_models
from evaluate import evaluate_and_plot
from threat_detection import detect_threats
from visualize import (plot_attack_distribution,
                       plot_threat_timeline,
                       plot_feature_importance,
                       plot_anomaly_scores,
                       plot_traffic_distribution)

def main():
    print("\n" + "="*60)
    print("  AI-POWERED CYBERSECURITY THREAT DETECTION SYSTEM")
    print("="*60 + "\n")

    df = load_dataset("data/network_data.csv")
    if df is None:
        return

    X, y, scaler, le = preprocess(df)
    plot_traffic_distribution(y, le)
    plot_attack_distribution(y, le)
    X, features = select_top_features(X, y)
    results, X_test, y_test = train_all_models(X, y)
    evaluate_and_plot(results, y_test)
    plot_anomaly_scores(results, X_test, y_test)
    alert_df = detect_threats(X_test, y_test, results)
    plot_threat_timeline(alert_df)
    plot_feature_importance(results['random_forest']['model'], features)

    print("\n[DONE] Project complete!")
    print("  Graphs saved in: images/")
    print("  Report saved in: outputs/")

if __name__ == "__main__":
    main()