# walking shortest path on OSM ways in run/teams/blue/data/zone_ways.json (BLUE private helper)
import json, math, heapq, sys
d=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'data','zone_ways.json')))
def hav(a,b,c,e):
    R=6371000; p1,p2=math.radians(a),math.radians(c); dp=p2-p1; dl=math.radians(e-b)
    h=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*R*math.asin(math.sqrt(h))
G={}; pos={}
bad={'motorway','motorway_link','construction','proposed'}
for e in d['elements']:
    t=e['tags']
    if t.get('highway') in bad or t.get('foot')=='no' or t.get('access')=='private': continue
    for (n1,g1),(n2,g2) in zip(zip(e['nodes'],e['geometry']),zip(e['nodes'][1:],e['geometry'][1:])):
        L=hav(g1['lat'],g1['lon'],g2['lat'],g2['lon'])
        pos[n1]=(g1['lat'],g1['lon']); pos[n2]=(g2['lat'],g2['lon'])
        G.setdefault(n1,[]).append((n2,L,e['tags'].get('name',''))); G.setdefault(n2,[]).append((n1,L,e['tags'].get('name','')))
def near(lat,lon): return min(pos,key=lambda n:hav(lat,lon,*pos[n]))
def sp(a,b):
    s,t=near(*a),near(*b); D={s:0}; P={}; q=[(0,s)]
    while q:
        dd,u=heapq.heappop(q)
        if u==t: break
        if dd>D[u]: continue
        for v,L,nm in G[u]:
            if dd+L<D.get(v,1e18): D[v]=dd+L; P[v]=(u,nm); heapq.heappush(q,(dd+L,v))
    path=[]; u=t; names=[]
    while u!=s:
        u,nm=P[u]; 
        if not names or names[-1]!=nm: names.append(nm)
    return D[t], hav(a[0],a[1],*pos[s]), hav(b[0],b[1],*pos[t]), list(reversed(names))
if __name__=='__main__':
    a=tuple(map(float,sys.argv[1:3])); b=tuple(map(float,sys.argv[3:5]))
    L,da,db,names=sp(a,b); print(f"walk {L:.0f} m (snap {da:.0f}/{db:.0f} m) ~{L/75:.0f} min flat @4.5km/h; via: {' > '.join(n for n in names if n)}")
