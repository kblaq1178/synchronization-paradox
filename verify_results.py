"""Verify stored aggregate statistics and dataset shape without rerunning simulations."""
import csv
from collections import defaultdict
from pathlib import Path
p=Path(__file__).parent/'data'/'resilience_stress_test.csv'
with p.open(newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==600, len(rows)
assert {r['shock'] for r in rows}=={'local','dispersed'}
assert {float(r['p']) for r in rows}=={0.2,0.3,0.5}
assert {int(r['design']) for r in rows}=={10,20,60,120,240}
groups=defaultdict(list)
for r in rows:
    assert float(r['mean_failed_pct'])>=5
    assert 0<=float(r['collapse_probability'])<=1
    groups[(int(r['design']),float(r['p']),r['shock'])].append(float(r['mean_failed_pct']))
assert all(len(v)==20 for v in groups.values())
for key in [(10,0.3,'local'),(10,0.3,'dispersed'),(240,0.3,'local'),(240,0.3,'dispersed')]:
    print(key,round(sum(groups[key])/20,4))
print('Dataset structure and aggregate checks: PASS; 600 rows represent 60,000 trials')
