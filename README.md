# Enterprise Performance Intelligence
**Ghous Younas | Independent analytics portfolio | January 2027**

## Executive summary
A fictional consumer group needs consistent enterprise performance reporting across four regions and three departments. This project turns 2,196 synthetic operational records into an interactive executive dashboard and reproducible SQL analysis. The dashboard supports monthly, regional and departmental comparisons, weighted KPIs, loss-driver diagnostics and an illustrative 88% labor-efficiency target.

### Findings (simulation only)
- November efficiency: 85.22%, up from 81.82% in June (+3.40 percentage points).
- Quality: 98.62%; revenue: $19.00M; modeled margin proxy: 44.14%.
- South region: 81.66% efficiency, 2,943 productive hours needed to reach target at unchanged paid hours, with idle time the largest simulated loss (4,074 hours).
- Enterprise gap: approximately 4,899 productive hours in November; South accounts for approximately 60% of the shortfall. These are modeled opportunities, not realized savings.

## How to use
Open index.html directly in a browser; no server or external dependencies necessary. Select reporting month, region and department, and export the selected monthly aggregates. For GitHub Pages, upload the repository contents and publish the root index.html. To reproduce from scratch (Python 3 standard library):
```sh
python generate_data.py
python run_analysis.py
python build_dashboard.py
```

## Files
- index.html: standalone interactive dashboard
- data/operations.csv: daily synthetic data, June–November 2026
- generate_data.py: deterministic synthetic data generator
- sql/analysis.sql: monthly weighted KPIs, regional gaps, loss-driver ranking, department MoM
- run_analysis.py and sql/results/: validation and query outputs
- dashboard_template.html and build_dashboard.py: source and build
- powerbi/BUILD.md: DAX measures and Power BI Desktop recreation guide (PBIX not included)
- case_study.pdf: executive case study

## Data dictionary
One row per date × region × department. Hours are integer counts; all values are simulated. Paid hours = productive + idle + training + downtime. Units = processed units; accepted units = accepted processed units. Revenue = accepted units × modeled unit price; modeled cost = paid hours × $28 + units × $4.20. No actual employer information is represented.

## KPI definitions
- Efficiency = sum(productive hours) / sum(paid hours).
- Quality = sum(accepted units) / sum(units).
- Margin proxy = (sum(revenue) − sum(modeled cost)) / sum(revenue); excludes other expenses.
- Hours to target = max(0, 0.88 × paid hours − productive hours).
- All ratios are calculated from totals, not averaged percentages.

## Recommended action
Investigate idle-time causes in South, test an intervention, measure quality and efficiency against baseline, and scale only after results are validated. Synthetic data produces associations by design, not causal evidence, and recommendations are rule-based rather than live AI inference.

## Integrity and limitations
Independent educational simulation using AI-assisted development. No employer data, confidential systems, identifiers or proprietary workflows. Dataset is deterministic; SQL integrity checks reconcile paid hours and prevent duplicate grain and invalid accepted units. The HTML dashboard is functional; native Power BI implementation remains a manual build step. Inspect the SQL and DAX before presenting this project in interviews.
