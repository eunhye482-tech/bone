import json,glob,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
a=json.load(open(R+'data/all.json'));v={}
for f in glob.glob(R+'data/vl-*.json'): v.update(json.load(open(f)))
N={'front':'앞에서 본 모습','back':'뒤에서 본 모습','side':'왼쪽 옆에서 본 모습','fs':'왼쪽 앞에서 비스듬히 본 모습','bs':'왼쪽 뒤에서 비스듬히 본 모습','med':'몸 안쪽에서 본 모습','top':'위에서 본 모습','sole':'아래에서 본 모습'}
c={};o=[]
for e in a:
    n=c.get(e['s'],0);c[e['s']]=n+1
    o.append([e['id'],e['s'],e['r'],e['k'],e['o'],e['e'],int(e['a']),f"{e['s']}-{n//12}",n%12,e['f'],N[v[e['id']]]])
open(R+'data.json','w').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in o)+'\n]');print(len(o),c)
