import pandas as pd
import os

def load_dataset(filepath):
    print(f"[INFO] Loading dataset from: {filepath}")
    if not os.path.exists(filepath):
        print("[ERROR] File not found.")
        return None
    df = pd.read_csv(filepath)
    df.columns = df.columns.str.strip()
    print(f"[INFO] Shape: {df.shape}")
    print(f"\n[PREVIEW]\n{df.head(3)}")
    return df