import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler

def preprocess(df, label_column="Label"):
    print("[INFO] Preprocessing...")
    df = df.drop_duplicates()
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df = df.fillna(df.median(numeric_only=True))
    df.dropna(inplace=True)
    le = LabelEncoder()
    df[label_column] = le.fit_transform(df[label_column].astype(str))
    print(f"[INFO] Classes: {list(le.classes_)}")
    X = df.drop(columns=[label_column])
    y = df[label_column]
    X = X.select_dtypes(include=[np.number])
    scaler = StandardScaler()
    X_scaled = pd.DataFrame(scaler.fit_transform(X), columns=X.columns)
    print(f"[INFO] Done. Features: {X_scaled.shape[1]}, Samples: {X_scaled.shape[0]}")
    return X_scaled, y, scaler, le