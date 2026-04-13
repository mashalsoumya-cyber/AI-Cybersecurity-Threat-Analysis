import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

os.makedirs("images", exist_ok=True)


def plot_traffic_distribution(y, label_encoder):
    labels_all = [label_encoder.classes_[i] for i in y]
    binary = ["Normal" if l == "BENIGN" else "Attack" for l in labels_all]
    counts = pd.Series(binary).value_counts()
    colors = ['#2ecc71', '#e74c3c']
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    ax1.pie(counts.values, labels=counts.index, colors=colors,
            autopct='%1.1f%%', startangle=140, shadow=True)
    ax1.set_title('Traffic Distribution', fontsize=14, fontweight='bold')
    ax2.bar(counts.index, counts.values, color=colors, edgecolor='black', width=0.5)
    ax2.set_title('Attack vs Normal Count', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Count')
    plt.tight_layout()
    plt.savefig('images/attack_distribution.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("[INFO] Saved: images/attack_distribution.png")


def plot_anomaly_scores(results, X_test, y_test):
    iso_model = results['isolation_forest']['model']
    scores = iso_model.decision_function(X_test)
    threshold = -0.5
    is_attack = (y_test.values != 0)
    plt.figure(figsize=(12, 6))
    sns.set_theme(style='darkgrid', palette='muted')
    plt.scatter(range(len(scores)),
                scores,
                c=['#e74c3c' if a else '#2ecc71' for a in is_attack],
                alpha=0.4, s=10)
    plt.axhline(y=threshold, color='red', linestyle='--',
                linewidth=1.5, label=f'Threshold ({threshold})')
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor='#e74c3c', label='Attack'),
                       Patch(facecolor='#2ecc71', label='Normal')]
    plt.legend(handles=legend_elements, loc='lower right')
    plt.title('Isolation Forest Anomaly Scores', fontsize=14, fontweight='bold')
    plt.xlabel('Sample Index')
    plt.ylabel('Anomaly Score (lower = more suspicious)')
    plt.tight_layout()
    plt.savefig('images/anomaly_scores.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("[INFO] Saved: images/anomaly_scores.png")


def plot_attack_distribution(y, label_encoder):
    counts = y.value_counts()
    labels = [label_encoder.classes_[i] for i in counts.index]
    plt.figure(figsize=(12, 5))
    bars = plt.bar(labels, counts.values,
                   color=sns.color_palette("Set2", len(labels)),
                   edgecolor='black')
    plt.title("Attack Type Distribution in Dataset", fontsize=14, fontweight='bold')
    plt.xlabel("Attack Type")
    plt.ylabel("Count")
    plt.xticks(rotation=45, ha='right')
    for bar, val in zip(bars, counts.values):
        plt.text(bar.get_x() + bar.get_width()/2,
                 bar.get_height() + 100,
                 f'{val:,}', ha='center', fontsize=8)
    plt.tight_layout()
    plt.savefig("images/attack_types.png", dpi=150, bbox_inches='tight')
    plt.close()
    print("[INFO] Saved: images/attack_types.png")


def plot_threat_timeline(alert_df):
    if alert_df.empty:
        print("[INFO] No threats to plot.")
        return
    plt.figure(figsize=(12, 4))
    colors = {"ATTACK": "#e74c3c", "HIGH THREAT": "#8e44ad"}
    for level, color in colors.items():
        subset = alert_df[alert_df['threat_level'] == level]
        plt.scatter(subset['sample_id'], [level]*len(subset),
                    c=color, s=20, alpha=0.6, label=level)
    plt.title("Threat Detection Timeline", fontsize=14, fontweight='bold')
    plt.xlabel("Sample Index (simulates time)")
    plt.ylabel("Threat Level")
    plt.legend()
    plt.tight_layout()
    plt.savefig("images/threat_timeline.png", dpi=150, bbox_inches='tight')
    plt.close()
    print("[INFO] Saved: images/threat_timeline.png")


def plot_feature_importance(model, feature_names, top_n=15):
    importances = pd.Series(model.feature_importances_, index=feature_names)
    top = importances.nlargest(top_n).sort_values()
    plt.figure(figsize=(10, 6))
    colors = plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(top)))
    top.plot(kind='barh', color=colors)
    plt.title(f"Top {top_n} Feature Importances - Random Forest",
              fontsize=14, fontweight='bold')
    plt.xlabel("Importance Score")
    plt.tight_layout()
    plt.savefig("images/feature_importance.png", dpi=150, bbox_inches='tight')
    plt.close()
    print("[INFO] Saved: images/feature_importance.png")