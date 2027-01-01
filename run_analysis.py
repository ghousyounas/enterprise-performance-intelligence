"""Run SQL with SQLite and export readable result CSVs; no dependencies."""
import csv, sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
with (p/'data/operations.csv').open() as f: rows=list(csv.DictReader(f))
con=sqlite3.connect(':memory:')
cols=list(rows[0])
types=['TEXT']*3+['INTEGER']*7+['REAL']*2
con.execute('CREATE TABLE operations ('+','.join(c+' '+t for c,t in zip(cols,types))+')')
con.executemany('INSERT INTO operations VALUES ('+','.join('?' for _ in cols)+')',[tuple(row[c] for c in cols) for row in rows])
assert con.execute('SELECT COUNT(*) FROM operations WHERE paid_hours<>productive_hours+idle_hours+training_hours+downtime_hours OR accepted_units>units OR productive_hours<0').fetchone()[0]==0
assert con.execute('SELECT COUNT(*) FROM (SELECT date,region,department,COUNT(*) n FROM operations GROUP BY 1,2,3 HAVING n>1)').fetchone()[0]==0
out=p/'sql/results';out.mkdir(exist_ok=True)
names=['monthly_kpis','regional_scorecard','loss_rankings','department_mom']
for name,query in zip(names,'\n'.join(line for line in (p/'sql/analysis.sql').read_text().splitlines() if not line.strip().startswith('--')).split(';')):
    cur=con.execute(query); data=cur.fetchall()
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer=csv.writer(f);writer.writerow([d[0] for d in cur.description]);writer.writerows(data)
    print(name, len(data))
print('Integrity checks passed.')
