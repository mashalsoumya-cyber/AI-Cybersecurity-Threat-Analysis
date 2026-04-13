import pandas as pd
import os

columns = [
    "duration","protocol_type","service","flag","src_bytes","dst_bytes","land",
    "wrong_fragment","urgent","hot","num_failed_logins","logged_in",
    "num_compromised","root_shell","su_attempted","num_root","num_file_creations",
    "num_shells","num_access_files","num_outbound_cmds","is_host_login",
    "is_guest_login","count","srv_count","serror_rate","srv_serror_rate",
    "rerror_rate","srv_rerror_rate","same_srv_rate","diff_srv_rate",
    "srv_diff_host_rate","dst_host_count","dst_host_srv_count",
    "dst_host_same_srv_rate","dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate","dst_host_srv_diff_host_rate",
    "dst_host_serror_rate","dst_host_srv_serror_rate",
    "dst_host_rerror_rate","dst_host_srv_rerror_rate","Label"
]

df = pd.read_csv(
    "data/kddcup.data_10_percent.csv",
    names=columns,
    index_col=False
)

df["Label"] = df["Label"].str.replace(".", "", regex=False).str.strip()
df["Label"] = df["Label"].apply(lambda x: "BENIGN" if x == "normal" else x.upper())

os.makedirs("data", exist_ok=True)
df.to_csv("data/network_data.csv", index=False)

print(f"Done! Shape: {df.shape}")
print(f"\nLabel distribution:\n{df['Label'].value_counts()}")
print(f"\nSaved to data/network_data.csv")