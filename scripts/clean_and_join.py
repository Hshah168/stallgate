import pandas as pd

cost = pd.read_csv("data/cost_variance.csv")
sched = pd.read_csv("data/schedule_variance.csv")
cio = pd.read_csv("data/cio_rating.csv")
perf = pd.read_csv("data/performance_metrics.csv")
ai = pd.read_csv("data/ai_inventory.csv")

# --- Step 5: reshape cost & schedule variance from long to wide ---
cost_wide = cost.pivot_table(
    index=["agencyName", "fiscalYear"],
    columns="costVariance",
    values="numberOfProjects",
    aggfunc="sum"
).reset_index().rename(columns={"Low": "cost_low", "Medium": "cost_med", "High": "cost_high"})

sched_wide = sched.pivot_table(
    index=["agencyName", "fiscalYear"],
    columns="scheduleVariance",
    values="numberOfProjects",
    aggfunc="sum"
).reset_index().rename(columns={"Low": "sched_low", "Medium": "sched_med", "High": "sched_high"})

cio_wide = cio.pivot_table(
    index="agencyName",
    columns="cioRating",
    values="amount",
    aggfunc="sum"
).reset_index()

perf_wide = perf.pivot_table(
    index="agencyName",
    columns="targetMet",
    values="count",
    aggfunc="sum"
).reset_index()

# --- Step 6: summarize the AI file per agency ---
deployed_stages = ["Operation and Maintenance", "In production", "In mission"]
stalled_stages = ["Initiated", "Acquisition and/or Development", "Planned", "Implementation and Assessment"]

ai_summary = ai.groupby("3_agency").agg(
    total_ai_usecases=("2_use_case_name", "count"),
    deployed=("16_dev_stage", lambda x: x.isin(deployed_stages).sum()),
    stalled=("16_dev_stage", lambda x: x.isin(stalled_stages).sum()),
    retired=("16_dev_stage", lambda x: (x == "Retired").sum())
).reset_index().rename(columns={"3_agency": "agencyName"})

ai_summary["stall_rate"] = ai_summary["stalled"] / (ai_summary["deployed"] + ai_summary["stalled"])

# --- Step 7: final join ---
master = cost_wide.merge(sched_wide, on=["agencyName", "fiscalYear"], how="left") \
                   .merge(cio_wide, on="agencyName", how="left") \
                   .merge(perf_wide, on="agencyName", how="left") \
                   .merge(ai_summary, on="agencyName", how="left")

master.to_csv("data/stallgate_master.csv", index=False)

print(master.shape)
print(master.head(10))
print(sorted(ai['3_agency'].unique()))