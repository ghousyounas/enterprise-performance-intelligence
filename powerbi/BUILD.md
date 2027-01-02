# Power BI Desktop reproduction
This is a build guide, not a native PBIX file. Load data/operations.csv with Get Data > Text/CSV. Rename the query Operations. Set date to Date, hours and units to whole numbers, and financial values to decimal numbers. Create these measures in the Operations table:

```dax
Paid Hours = SUM(Operations[paid_hours])
Productive Hours = SUM(Operations[productive_hours])
Efficiency = DIVIDE([Productive Hours], [Paid Hours])
Total Units = SUM(Operations[units])
Accepted Units = SUM(Operations[accepted_units])
Quality = DIVIDE([Accepted Units], [Total Units])
Revenue = SUM(Operations[revenue_usd])
Modeled Cost = SUM(Operations[modeled_cost_usd])
Margin Proxy = DIVIDE([Revenue] - [Modeled Cost], [Revenue])
Target = 0.88
Gap to Target (pp) = ([Efficiency] - [Target]) * 100
Hours to Target = MAX(0, [Target] * [Paid Hours] - [Productive Hours])
Idle Hours = SUM(Operations[idle_hours])
Training Hours = SUM(Operations[training_hours])
Downtime Hours = SUM(Operations[downtime_hours])
```

Create calendar table: Calendar = CALENDAR(MIN(Operations[date]), MAX(Operations[date]))
Create calendar calculated column: Month = FORMAT('Calendar'[Date], "yyyy-MM")
Mark Calendar as date table and create one-to-many relationship Calendar[Date] -> Operations[date].
Create measure:
```dax
Prior Month Efficiency = CALCULATE([Efficiency], DATEADD('Calendar'[Date], -1, MONTH))
MoM Efficiency (pp) = IF(NOT ISBLANK([Prior Month Efficiency]), ([Efficiency]-[Prior Month Efficiency])*100)
```
Format Efficiency, Quality, Margin Proxy, Target as percentages. Create region, department and month slicers; four cards, regional matrix, trend chart with target reference line, and clustered column chart for the three loss measures. For trend chart, turn off the month slicer's visual interaction and retain region/department filters. Compare November unfiltered cards to SQL results: efficiency 85.22%, quality 98.62%, revenue $18,997,090, margin proxy 44.14%. Publish only after validating values.
