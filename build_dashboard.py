"""Build standalone dashboard from the same CSV used by SQL."""
import csv,json
from pathlib import Path
from collections import defaultdict
p=Path(__file__).resolve().parent
agg=defaultdict(lambda:defaultdict(float))
for r in csv.DictReader((p/'data/operations.csv').open()):
    k=(r['date'][:7],r['region'],r['department'])
    for col,v in r.items():
        if col not in ('date','region','department'):agg[k][col]+=float(v)
rows=[dict(month=m,region=r,department=d,**a) for (m,r,d),a in sorted(agg.items())]
(p/'index.html').write_text((p/'dashboard_template.html').read_text().replace('__DATA__',json.dumps(rows,separators=(',',':'))))
