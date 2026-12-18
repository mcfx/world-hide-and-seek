import json, math
from collections import defaultdict
import os
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data')+os.sep  # BLUE's local data folder (not published)
ways=json.load(open(B+'zone_ways.json'))['elements']
pois=json.load(open(B+'pois.json'))['elements']
C=(38.71505,-9.12874)
def hav(a,b,c,d):
    R=6371000; p1,p2=math.radians(a),math.radians(c); dp=p2-p1; dl=math.radians(d-b)
    h=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*R*math.asin(math.sqrt(h))
cats=defaultdict(list)
for e in pois:
    t=e['tags']; la=e.get('lat') or e['center']['lat']; lo=e.get('lon') or e['center']['lon']
    nm=t.get('name') or (e['type']+str(e['id']))
    if t.get('tourism')=='museum': cats['museum'].append((la,lo,nm))
    elif t.get('amenity')=='hospital': cats['hospital'].append((la,lo,nm))
    elif t.get('amenity')=='library': cats['library'].append((la,lo,nm))
    elif t.get('amenity')=='cinema': cats['cinema'].append((la,lo,nm))
    elif t.get('tourism') in ('zoo','aquarium') or t.get('zoo'): cats['zoo'].append((la,lo,nm))
    elif t.get('leisure')=='golf_course': cats['golf'].append((la,lo,nm))
    elif t.get('leisure')=='park': cats['park'].append((la,lo,nm))
ORDER=['museum','park','hospital','library','cinema','zoo','golf']
def nearest(la,lo):
    return tuple(min(cats[k],key=lambda p:hav(la,lo,p[0],p[1]))[2] if cats[k] else None for k in ORDER)
bad={'motorway','motorway_link','construction','proposed'}
segs=[]
for e in ways:
    t=e['tags']
    if t.get('highway') in bad or t.get('access')=='private' or t.get('foot')=='no': continue
    g=e['geometry']
    for a,b in zip(g,g[1:]):
        L=hav(a['lat'],a['lon'],b['lat'],b['lon']); n=max(1,int(L//8))
        for i in range(n):
            f=(i+0.5)/n; la=a['lat']+f*(b['lat']-a['lat']); lo=a['lon']+f*(b['lon']-a['lon'])
            if hav(C[0],C[1],la,lo)<=805: segs.append((la,lo,L/n,t.get('name',''),t.get('highway')))
cell=defaultdict(float); cellpts=defaultdict(list)
for la,lo,L,nm,hw in segs:
    k=nearest(la,lo); cell[k]+=L; cellpts[k].append((la,lo,nm))
if __name__=='__main__':
    import sys
    tot=sum(cell.values()); print('total path m in zone',round(tot),'cells',len(cell))
    for k,v in sorted(cell.items(),key=lambda x:-x[1])[:15]: print(round(v),k)
    for name,(la,lo) in [('FornoGale',(38.71066,-9.12969)),('Azinhal',(38.71139,-9.12849)),('MilPatacas',(38.71268,-9.12586)),('Cortumes',(38.71076,-9.12877)),('Rosendo',(38.71366,-9.13616)),('Alegrete',(38.71797,-9.13423)),('Cativos',(38.71161,-9.12859)),('Penabuquel',(38.71172,-9.12726)),('Corvinha',(38.71139,-9.12987)),('Armazens',(38.70943,-9.13059)),('Caridade',(38.70942,-9.13259)),('Clerigos',(38.71307,-9.12786)),('Leao',(38.7132,-9.13207)),('Mirante',(38.71668,-9.12187)),('Vidros',(38.71695,-9.12438))]:
        k=nearest(la,lo); print(name, round(hav(C[0],C[1],la,lo)), round(cell[k]), k)
