import pandas as pd

master = pd.read_csv("data/stallgate_master.csv")

df = master.dropna(subset=["stall_rate"]).copy()
print(f"Agencies with AI data: {len(df)} out of {len(master)}")
print(df["agencyName"].tolist())
df["cost_risk_rate"] = df["cost_high"] / (df["cost_low"] + df["cost_med"] + df["cost_high"])
df["sched_risk_rate"] = df["sched_high"] / (df["sched_low"] + df["sched_med"] + df["sched_high"])
df["perf_miss_rate"] = df["Not Met"] / (df["Met"] + df["Not Met"])

print(df[["agencyName", "cost_risk_rate", "sched_risk_rate", "perf_miss_rate", "stall_rate"]])

df["perf_miss_rate"] = df["perf_miss_rate"].fillna(df["perf_miss_rate"].mean())

df["risk_index"] = (
    df["cost_risk_rate"] +
    df["sched_risk_rate"] +
    df["perf_miss_rate"] +
    df["stall_rate"]
) / 4

df_sorted = df.sort_values("risk_index", ascending=False)
print(df_sorted[["agencyName", "cost_risk_rate", "sched_risk_rate", "perf_miss_rate", "stall_rate", "risk_index"]].to_string(index=False))

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

features = df[["cost_risk_rate", "sched_risk_rate", "perf_miss_rate", "stall_rate"]]

scaler = StandardScaler()
features_scaled = scaler.fit_transform(features)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(features_scaled)

for c in sorted(df["cluster"].unique()):
    print(f"\n--- Cluster {c} ---")
    print(df[df["cluster"] == c][["agencyName", "cost_risk_rate", "sched_risk_rate", "perf_miss_rate", "stall_rate", "risk_index"]].to_string(index=False))

df.to_csv("data/stallgate_scored.csv", index=False)

print(df[["agencyName", "deployed", "stalled", "stall_rate"]].sort_values("stall_rate", ascending=False))

df["total_ai_projects"] = df["deployed"] + df["stalled"]
df["confidence"] = df["total_ai_projects"].apply(
    lambda n: "Low (n<5)" if n < 5 else ("Medium (n<15)" if n < 15 else "High")
)

print(df[["agencyName", "total_ai_projects", "stall_rate", "confidence", "risk_index", "cluster"]]
      .sort_values("risk_index", ascending=False).to_string(index=False))

df.to_csv("data/stallgate_scored.csv", index=False)