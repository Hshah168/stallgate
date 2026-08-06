import pandas as pd

df = pd.read_csv("data/stallgate_scored.csv")

# Pseudo-CPI: 1.0 = no cost risk, drops below 1.0 as cost_risk_rate rises
df["pseudo_cpi"] = 1 - df["cost_risk_rate"]

# Pseudo-SPI: same logic for schedule
df["pseudo_spi"] = 1 - df["sched_risk_rate"]

print(df[["agencyName", "pseudo_cpi", "pseudo_spi", "risk_index", "confidence"]]
      .sort_values("pseudo_cpi").to_string(index=False))

raid_log = [
    {
        "Agency": "Department of State",
        "Type": "Risk",
        "Description": "94% AI stall rate combined with elevated schedule variance (20.7%) suggests pilots are not progressing past initial development stages",
        "Evidence": "34 total AI use cases, 32 stalled, sched_risk_rate=0.207",
        "Confidence": "High (n=34)"
    },
    {
        "Agency": "National Archives and Records Administration",
        "Type": "Risk",
        "Description": "100% stall rate with no deployed AI use cases despite moderate cost/schedule discipline",
        "Evidence": "9 total AI use cases, 0 deployed",
        "Confidence": "Medium (n=9) — directional, not conclusive"
    },
    {
        "Agency": "Office of Personnel Management",
        "Type": "Assumption",
        "Description": "100% stall rate cannot be treated as a stable organizational pattern given sample size",
        "Evidence": "Only 2 total AI use cases recorded",
        "Confidence": "Low (n=2) — flagged, not actionable without more data"
    },
    {
        "Agency": "Department of the Interior",
        "Type": "Risk",
        "Description": "92% stall rate on the largest AI portfolio in the dataset — indicates a scaling problem, not a pilot-stage problem",
        "Evidence": "180 total AI use cases, 166 stalled, cost_risk_rate=0.145",
        "Confidence": "High (n=180)"
    },
    {
        "Agency": "Department of Commerce",
        "Type": "Issue",
        "Description": "Highest cost variance in dataset (22.9% of projects flagged High) combined with 85% stall rate — cost overruns may be contributing directly to stalled delivery",
        "Evidence": "54 total AI use cases, cost_risk_rate=0.229, stall_rate=0.852",
        "Confidence": "High (n=54)"
    },
]

raid_df = pd.DataFrame(raid_log)
raid_df.to_csv("data/stallgate_raid_log.csv", index=False)
print(raid_df.to_string(index=False))

low_stall = df[df["stall_rate"] < 0.25][["agencyName", "cost_risk_rate", "sched_risk_rate", "stall_rate"]]
high_stall = df[df["stall_rate"] > 0.75][["agencyName", "cost_risk_rate", "sched_risk_rate", "stall_rate"]]

print("\n--- Low-stall agencies (stall_rate < 0.25) ---")
print(low_stall.to_string(index=False))

print("\n--- High-stall agencies (stall_rate > 0.75) ---")
print(high_stall.to_string(index=False))

print("\nLow-stall avg cost_risk_rate:", low_stall["cost_risk_rate"].mean())
print("High-stall avg cost_risk_rate:", high_stall["cost_risk_rate"].mean())
print("Low-stall avg sched_risk_rate:", low_stall["sched_risk_rate"].mean())
print("High-stall avg sched_risk_rate:", high_stall["sched_risk_rate"].mean())

gate_criteria = [
    {
        "Gate": "Pilot → Development",
        "Criterion": "Cost variance flagged 'High' on fewer than 5% of active investments",
        "Rationale": "Low-stall agencies averaged 1.5% high-cost-variance projects vs 10.7% for high-stall agencies — a ~7x gap, the strongest single differentiator found",
        "Evidence": "df cost_risk_rate comparison, low-stall vs high-stall groups"
    },
    {
        "Gate": "Development → Production",
        "Criterion": "Schedule slippage alone should not block advancement without a cost-variance signal present",
        "Rationale": "Schedule variance was nearly identical between low-stall (7.8%) and high-stall (8.9%) agencies — schedule delay alone doesn't predict stalling in this dataset",
        "Evidence": "df sched_risk_rate comparison, low-stall vs high-stall groups"
    },
    {
        "Gate": "Portfolio Review (quarterly)",
        "Criterion": "Any agency with stall_rate > 75% and n >= 15 use cases should trigger a structural portfolio review, not a per-project fix",
        "Rationale": "High-stall agencies with adequate sample sizes (State, Interior, Commerce, EPA) show the pattern across dozens of use cases — a system-level issue, not isolated project failures",
        "Evidence": "df stall_rate + confidence flag, n>=15 subset"
    },
    {
        "Gate": "Data Sufficiency Gate",
        "Criterion": "Do not report a stall rate as an organizational finding unless n >= 15",
        "Rationale": "OPM's 100% stall rate is built on 2 use cases and is not statistically stable; NARA's 9-case sample warrants caution",
        "Evidence": "confidence flag distribution across dataset"
    },
]

gate_df = pd.DataFrame(gate_criteria)
gate_df.to_csv("data/stallgate_gate_criteria.csv", index=False)
print(gate_df.to_string(index=False))