import re,json,sys,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R=os.path.join(os.environ.get('MODEL_DIR',ROOT+'/../3d-anatomy'),'public/data/systems.json')
D=ROOT+'/data/'
allm=json.load(open(R)); names={}
for s in ['skeletal','joints','muscular','nervous','lymphatic']:
    for n in allm[s]: names.setdefault(re.sub(r'\.[lr]$','',n),[]).append(n)
def glob(p):
    p=p.strip()
    if re.search(r'\.[lr]$',p) and p[:-2] in names: return [p]
    rx=re.compile(re.escape(p).replace(r'\*','.*')+'$')
    r=[b for b in names if rx.match(b)]
    if not r: print('NO MESH',p); 
    return r
rings={'lig-coraco-acromial-ligament': ['Acromioclavicular ligament.l', 'Trapezoid ligament.l'], 'lig-superior-transverse-scapular-ligament': ['Conoid ligament.l']}
out=[];used=set();ids={}
for s,n in [('bone',3),('joint',3),('lig',2),('muscle',4),('nerve',4),('lymph',3)]:
    for l in open(D+s+'.txt'):
        l=l.strip('\n')
        if not l or l[0]=='#':continue
        x=l.split('|')
        if len(x)!=5+n: print('FIELDS',s,len(x),l[:60]);continue
        m=x[4];ap=m.startswith('~');nr=m.startswith('~~');m=m.lstrip('~');a,_,b=m.partition('>')
        A=[q for p in a.split(';') for q in glob(p)]
        B=[q for p in b.split(';') if p for q in glob(p)]
        used|=set(A) if not ap else set()
        i=s+'-'+re.sub(r'[^a-z0-9]+','-',x[3].lower()).strip('-')[:48]
        if i in ids: print('DUP',i)
        ids[i]=1
        out.append(dict(ring=rings.get(i),id=i,s=s,r=x[0],k=x[1],o=x[2],e=x[3],a=ap,f=x[5:],A=A,B=[q for q in B if q not in A],two=ap and not nr and len(a.split(';'))==2 and '*' not in a))
json.dump(out,open(D+'all.json','w'),ensure_ascii=False)
from collections import Counter
print(len(out),Counter(o['s'] for o in out),'approx',Counter(o['s'] for o in out if o['a']))
if '-u' in sys.argv:
    for s in ['skeletal','joints','muscular','nervous','lymphatic']:
        print('\nUNUSED',s,sorted({re.sub(r'\.[lr]$','',n) for n in allm[s]}-used))
