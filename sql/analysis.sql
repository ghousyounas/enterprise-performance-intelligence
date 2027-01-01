-- SQLite. Import operations.csv into operations using run_analysis.py.
-- 1: enterprise monthly KPI trend; ratios use summed denominators.
SELECT substr(date,1,7) AS month, SUM(paid_hours) AS paid_hours,
       ROUND(100.0*SUM(productive_hours)/NULLIF(SUM(paid_hours),0),2) AS efficiency_pct,
       ROUND(100.0*SUM(accepted_units)/NULLIF(SUM(units),0),2) AS quality_pct,
       ROUND(SUM(revenue_usd),2) AS revenue_usd,
       ROUND(SUM(modeled_cost_usd),2) AS modeled_cost_usd,
       ROUND(100.0*(SUM(revenue_usd)-SUM(modeled_cost_usd))/NULLIF(SUM(revenue_usd),0),2) AS margin_proxy_pct
FROM operations GROUP BY month ORDER BY month;
-- 2: latest month regional scorecard and hours needed to meet the illustrative 88% target.
SELECT region, SUM(paid_hours) AS paid_hours,
       ROUND(100.0*SUM(productive_hours)/SUM(paid_hours),2) AS efficiency_pct,
       ROUND(MAX(0,0.88*SUM(paid_hours)-SUM(productive_hours)),1) AS hours_to_target,
       SUM(idle_hours) AS idle_hours, SUM(training_hours) AS training_hours,
       SUM(downtime_hours) AS downtime_hours
FROM operations WHERE date LIKE '2026-11-%' GROUP BY region ORDER BY efficiency_pct;
-- 3: latest-month loss driver ranking by region, using UNION ALL.
WITH losses AS (
 SELECT region,'Idle' AS driver,SUM(idle_hours) AS hours FROM operations WHERE date LIKE '2026-11-%' GROUP BY region
 UNION ALL SELECT region,'Training',SUM(training_hours) FROM operations WHERE date LIKE '2026-11-%' GROUP BY region
 UNION ALL SELECT region,'Downtime',SUM(downtime_hours) FROM operations WHERE date LIKE '2026-11-%' GROUP BY region
)
SELECT region,driver,hours,RANK() OVER (PARTITION BY region ORDER BY hours DESC) AS driver_rank
FROM losses ORDER BY region,driver_rank;
-- 4: month-over-month change in efficiency, percentage points, by department.
WITH monthly AS (
 SELECT substr(date,1,7) AS month,department,100.0*SUM(productive_hours)/SUM(paid_hours) AS efficiency
 FROM operations GROUP BY month,department
)
SELECT month,department,ROUND(efficiency,2) AS efficiency_pct,
 ROUND(efficiency-LAG(efficiency) OVER (PARTITION BY department ORDER BY month),2) AS mom_change_pp
FROM monthly ORDER BY department,month;
