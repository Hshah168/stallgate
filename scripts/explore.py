import pandas as pd

cost = pd.read_csv("data/cost_variance.csv")
sched = pd.read_csv("data/schedule_variance.csv")
cio = pd.read_csv("data/cio_rating.csv")
perf = pd.read_csv("data/performance_metrics.csv")
ai = pd.read_csv("data/ai_inventory.csv")

for name, df in [("cost", cost), ("sched", sched), ("cio", cio), ("perf", perf), ("ai", ai)]:
    print(name, df.shape)
    print(df.head(3))
    print(df.dtypes, "\n")
    print(ai.columns.tolist())
    print(ai[['2_use_case_name', '3_agency', '3_abr']].head(10))
    print(ai['16_dev_stage'].value_counts())