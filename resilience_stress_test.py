import random,csv,statistics as st,networkx as nx
from pathlib import Path
N=100; K=20; T=100; S=20261118
rows=[]
for bridges in [10,20,60,120,240]:
 for rep in range(K):
  r=random.Random(S+rep); g=nx.Graph();g.add_nodes_from(range(N))
  for j in range(5):
   for i in range(20):g.add_edge(j*20+i,j*20+(i+1)%20)
  internal=[(a,b) for a in range(N) for b in range(a+1,N) if a//20==b//20 and not g.has_edge(a,b)]
  external=[(a,b) for a in range(N) for b in range(a+1,N) if a//20!=b//20]
  base=[(j*20,((j+1)%5)*20) for j in range(5)]
  # 100 ring edges impose maximum 200 cross edges; use connected within-group paths (95 edges), so cap cross edges at 200.
  if bridges>200:
   # near-random comparator: connected global ring plus random remaining edges
   g=nx.cycle_graph(N); candidates=[(a,b) for a in range(N) for b in range(a+1,N) if not g.has_edge(a,b)];g.add_edges_from(r.sample(candidates,200))
  else:
   g.add_edges_from(r.sample(internal,200-bridges));g.add_edges_from(base);g.add_edges_from(r.sample([e for e in external if e not in base and (e[1],e[0]) not in base],bridges-5))
  assert g.number_of_edges()==300 and nx.is_connected(g)
  adj=[sorted(g[i]) for i in range(N)]; path=nx.average_shortest_path_length(g); actual=sum(a//20!=b//20 for a,b in g.edges)
  for p in [.2,.3,.5]:
   for shock in ['local','dispersed']:
    rr=random.Random(S+rep*100+int(p*10)*2+(shock=='dispersed'))
    vals=[]
    for t in range(T):
     j=rr.randrange(5); seeds=rr.sample(range(j*20,j*20+20),5) if shock=='local' else [i*20+rr.randrange(20) for i in range(5)]
     f=set(seeds);q=list(seeds)
     for a in q:
      for b in adj[a]:
       if b not in f and rr.random()<p:f.add(b);q.append(b)
     vals.append(len(f))
    rows.append([bridges,rep,p,shock,actual,path,st.mean(vals),sum(v>50 for v in vals)/T])
with open(Path(__file__).with_name('resilience_stress_test.csv'),'w',newline='') as f:
 w=csv.writer(f);w.writerow(['design','graph','p','shock','cross_edges','path_length','mean_failed_pct','collapse_probability']);w.writerows(rows)
for b in [10,20,60,120,240]:
 a=[r for r in rows if r[0]==b and r[2]==.3 and r[3]=='local'];d=[r for r in rows if r[0]==b and r[2]==.3 and r[3]=='dispersed'];print(b,*(round(st.mean(r[i] for r in a),3) for i in [4,5,6,7]),round(st.mean(r[6] for r in d),3),round(st.stdev(r[6] for r in a),3))
