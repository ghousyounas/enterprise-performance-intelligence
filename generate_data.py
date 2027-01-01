"""Generate the fictional Meridian Consumer Group dataset. Standard library only."""
import csv, datetime as dt, random
from pathlib import Path
ROOT=Path(__file__).resolve().parent
random.seed(20270101)
regions=['North','Central','South','West']
departments=['Distribution','Customer Operations','Fulfillment']
rows=[]
for month in range(6,12):
    date=dt.date(2026,month,1)
    while date.month==month:
        for ri,region in enumerate(regions):
            for di,department in enumerate(departments):
                paid=round((400+ri*50+di*40)*(0.83 if date.weekday()>=5 else 1)*random.uniform(.93,1.07))
                # All losses are simulated categories, not observations of actual operations.
                idle=round(paid*(.065+(region=='South')*.038-(month-6)*.003+random.uniform(-.009,.009)))
                training=round(paid*(.043+di*.006+random.uniform(-.008,.008)))
                downtime=round(paid*(.055-(month-6)*.004+(region=='South')*.012+random.uniform(-.01,.01)))
                productive=paid-idle-training-downtime
                units=round(productive*(8+di)*random.uniform(.96,1.04))
                accepted=round(units*(.981+(month-6)*.0012-ri*.0005))
                revenue=round(accepted*(12+di*2),2)
                cost=round(paid*28+units*4.2,2)
                rows.append(dict(date=date.isoformat(),region=region,department=department,paid_hours=paid,productive_hours=productive,idle_hours=idle,training_hours=training,downtime_hours=downtime,units=units,accepted_units=accepted,revenue_usd=revenue,modeled_cost_usd=cost))
        date+=dt.timedelta(days=1)
with (ROOT/'data'/'operations.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print(f'{len(rows)} records')
