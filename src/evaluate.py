import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import os
from sklearn.metrics import confusion_matrix, classification_report

def evaluate_and_plot(results, y_test, label_names=None):
    os.makedirs("images", exist_ok=True)
    rf_pred = results['random_forest']['predictions']
    print("\n[CLASSIFICATION REPORT]")
    print(classification_report(y_test, rf_pred, zero_division=0))

    cm = confusion_matrix(y_test, rf_pred)
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.title("Confusion Matrix - Random Forest")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.tight_layout()
    plt.savefig("images/confusion_matrix.png", dpi=150)
    plt.close()
    print("[INFO] Saved: images/confusion_matrix.png")

    model_names = ['Random Forest', 'Logistic Regression']
    accuracies = [results['random_forest']['accuracy']*100,
                  results['logistic_regression']['accuracy']*100]
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(model_names, accuracies, color=['#3B8BD4', '#1D9E75'])
    ax.set_title("Model Accuracy Comparison")
    ax.set_ylabel("Accuracy (%)")
    ax.set_ylim([0, 110])
    for bar, val in zip(bars, accuracies):
        ax.text(bar.get_x() + bar.get_width()/2, val+1,
                f"{val:.1f}%", ha='center', fontweight='bold')
    plt.tight_layout()
    plt.savefig("images/model_comparison.png", dpi=150)
    plt.close()
    print("[INFO] Saved: images/model_comparison.png")