import joblib
import os
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score

def train_all_models(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)
    print(f"[INFO] Train: {X_train.shape}, Test: {X_test.shape}")
    results = {}

    print("\n[INFO] Training Random Forest...")
    rf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    results['random_forest'] = {
        'model': rf, 'predictions': rf_pred,
        'accuracy': accuracy_score(y_test, rf_pred),
        'f1': f1_score(y_test, rf_pred, average='weighted', zero_division=0)
    }
    print(f"  Accuracy: {results['random_forest']['accuracy']*100:.2f}%")

    print("\n[INFO] Training Logistic Regression...")
    lr = LogisticRegression(max_iter=500, random_state=42)
    lr.fit(X_train, y_train)
    lr_pred = lr.predict(X_test)
    results['logistic_regression'] = {
        'model': lr, 'predictions': lr_pred,
        'accuracy': accuracy_score(y_test, lr_pred),
        'f1': f1_score(y_test, lr_pred, average='weighted', zero_division=0)
    }
    print(f"  Accuracy: {results['logistic_regression']['accuracy']*100:.2f}%")

    print("\n[INFO] Training Isolation Forest...")
    iso = IsolationForest(n_estimators=100, contamination=0.1, random_state=42)
    iso.fit(X_train)
    results['isolation_forest'] = {'model': iso, 'predictions': iso.predict(X_test)}

    os.makedirs("models", exist_ok=True)
    joblib.dump(rf, "models/random_forest.pkl")
    joblib.dump(lr, "models/logistic_regression.pkl")
    joblib.dump(iso, "models/isolation_forest.pkl")
    print("\n[INFO] All models saved.")
    return results, X_test, y_test