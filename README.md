# StallGate — AI Delivery Risk Diagnostic

**A portfolio governance diagnostic that identifies which organizations are structurally at risk of failing their AI initiatives — built on real U.S. federal government data, not synthetic data.**

## The Problem

Industry estimates put AI project failure rates near 80%, roughly double the failure rate of traditional IT projects, with hundreds of billions in enterprise AI spend producing no measurable return. Most public discussion of this problem is anecdotal. StallGate quantifies it using the most complete public dataset available with real cost, schedule, and deployment-stage data.

## What It Does

StallGate joins two real, independently published federal datasets by agency:

1. **[Federal IT Dashboard](https://www.itdashboard.gov)** — cost variance, schedule variance, CIO risk ratings, and performance metrics across 700+ major federal IT investments.
2. **[Federal AI Use Case Inventory](https://github.com/ombegov/2024-Federal-AI-Use-Case-Inventory)** — 1,757 real AI initiatives across federal agencies, including deployment stage (pilot, development, production, retired).

From this joined dataset, StallGate computes:

- **AI Stall Rate** — the share of an agency's AI use cases still stuck pre-production
- **A composite AI Delivery Risk Index** — a 4-component score (cost risk, schedule risk, performance miss rate, stall rate)
- **Three risk archetypes** via k-means clustering — *Systemic Strain*, *Cost-Driven Risk*, and *Mixed Signal*
- **A confidence flag** on every finding, based on sample size, so thin-data agencies (e.g., n=2) aren't presented with the same certainty as well-sampled ones (e.g., n=180)

## Key Finding

**Cost discipline, not schedule discipline, predicts whether AI pilots reach production.** Agencies with low AI stall rates averaged 1.5% of IT projects flagged high cost-variance, versus 10.7% for high-stall agencies — roughly a 7x gap. Schedule variance was nearly identical between the two groups (7.8% vs 8.9%) and did not predict stalling. The common assumption that AI projects stall because they run late is not supported by this data — cost control is the stronger signal.

## Project Management Layer

Beyond the analysis, StallGate translates findings into standard PM governance artifacts:

- **Pseudo-CPI/SPI** — cost/schedule performance proxies in EVM-style vocabulary (explicitly labeled as proxies, not true earned-value accounting, since the government doesn't publish planned-value/earned-value data at this granularity)
- **RAID Log** — a structured Risk/Assumption/Issue/Dependency register on the five highest-risk agencies
- **Stage-Gate Criteria** — four evidence-backed governance rules (e.g., "do not advance pilot to production if cost variance exceeds 5% of the portfolio") derived directly from what separates low-stall agencies from high-stall ones in the data


## Data Sources

- U.S. Federal IT Dashboard — itdashboard.gov (FY2025 agency-level CSV downloads)
- 2024 Federal AI Use Case Inventory — OMB, published per Executive Order requirements

## Limitations

- Federal data is used as the most complete public source with real cost/schedule actuals; the same scoring framework applies to enterprise AI portfolios given equivalent internal data.
- Pseudo-CPI/SPI are variance-bucket proxies, not true earned-value calculations.
- Agencies with fewer than 15 sampled AI use cases are flagged Low/Medium confidence and should be read directionally, not conclusively.

## Author

Hetal Shah — [LinkedIn](https://linkedin.com/in/shah-hetal) · [GitHub](https://github.com/Hshah168) · hetalshah5563@gmail.com
