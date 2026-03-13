import pandas as pd
from sklearn.preprocessing import MinMaxScaler

print("Loading dataset...")

# Load dataset
df = pd.read_csv("dataset.csv")

print("Dataset loaded successfully")

# Normalize features
scaler = MinMaxScaler()
cols = ["Questions", "Debates", "Bills"]
df[cols] = scaler.fit_transform(df[cols])

print("Features normalized")

# Create PPS score
df["PPS"] = (
    0.35 * (df["Attendance"] / 100) +
    0.30 * df["Questions"] +
    0.20 * df["Debates"] +
    0.15 * df["Bills"] -
    0.10 * (df["Criminal_Cases"] / 5)
)

print("PPS calculated")

# Create auction price
df["Price"] = 20 + df["PPS"] * 80
df["Price"] = df["Price"].round(2)

print("Price calculated")

# Save dataset
df.to_csv("dataset_scored.csv", index=False)

print("dataset_scored.csv created successfully!")