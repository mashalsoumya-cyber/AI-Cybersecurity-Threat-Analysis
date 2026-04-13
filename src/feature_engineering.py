import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def select_top_features(X, y, top_n=20):
    print(f"[INFO] Selecting top {top_n} features...")
    rf = RandomForestClassifier(n_estimators=50, random_state=42, n_jobs=-1)
    rf.fit(X, y)
    importances = pd.Series(rf.feature_importances_, index=X.columns)
    top_features = importances.nlargest(top_n).index.tolist()
    print(f"[INFO] Top features: {top_features[:5]} ...")
    return X[top_features], top_features