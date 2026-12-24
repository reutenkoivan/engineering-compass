"""Historical analysis. Requires the private P2 archive listed in ../../archives.md. Usage: unpack pilot-evidence.zip into pilot/, then python3 -B analyze.py."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,json,sys,subprocess,itertools,hashlib,re
def read(f):return json.loads(Path('pilot',f).read_text())
def csvrows(f):return list(csv.DictReader(open(Path('pilot',f),encoding='utf-8-sig')))
def out(f,rows):
 with open(f,'w',encoding='utf-8-sig',newline='')as file:
  w=csv.DictWriter(file,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def compare(a,b):
 n=0
 for x,y in zip(a,b):
  if (x['command'],x['hash'])!=(y['command'],y['hash']):break
  n+=1
 return n
assert __debug__
subprocess.run([sys.executable,'-B','verify.py'],cwd='pilot',check=True)
rows=[];groups=defaultdict(list);info={};keys={};extra=[]
for s,proto in [(1,'protocol.json'),(2,'protocol2.json'),(4,'finalrun/protocol.json')]:
 p=read(proto)
 for pair in p['order']:
  i=pair['item'];m=pair['mode'];name=pair['pair'];target=p['alt'][i]['path']
  for c in read(f'series{s}/{name}/result.json')['runs']:
   a=c['arm'];variant=('C'if s==4 and a=='B'else a)
   for t in c['turns']:
    ix=t['ix'];tag=f'{s}/{name}/{a}/{ix}'
    info[tag]=t
    assert not t['compaction']
    if ix==1:
     assert not t['trace'] and not t['reads']
     continue
    reads=t['reads'];rset=sorted(set(f for f in reads if f.startswith('rules/')))
    oth=[f for f in rset if f not in (target,'/'.join(target.split('/')[:2])+'.md')]
    ops=[x['command'] for x in t['trace']]
    found=[j+1 for j,r in enumerate(t['trace'])if sum(r['observed'])]
    assert bool(found)==(target in reads)
    if s==4 and m=='force':assert found==[len(ops)]
    if s==1 and ix==2 and ops:
     assert found[0]==1 and target in ops[0]
     if m=='force':assert 'SKILL.md' in ops[0]
    issue='none'
    if t['order']:
     if s==1 and ix==2:issue='target-first'
     elif any(re.search(r'\brg\b|\bgrep\s+-[a-zA-Z]*[rR]',op)for op in ops):
      issue='recursive'
     else:
      assert any('context-map.md'in op and 'grep'in op for op in ops)
      issue='filtered-map'
    good=bool(found and not t['order'])
    required=['SKILL.md','workflow.md','context-map.md','/'.join(target.split('/')[:2])+'.md',target]
    if good:assert [reads.index(f) for f in required]==sorted(reads.index(f) for f in required)
    coord=all(x in reads for x in ('principles.md','workflow/coordinator/execution.md'))
    matched=t['answer'].strip()==p['alt'][i]['expected'][ix]
    r=dict(key=tag,series=s,mode=m,variant=variant,subject=i,stage=['entry','reuse','transfer'][ix],rep=pair['rep'],input=t['tokens'],calls=len(t['per_call']),commands=len(ops),correct=int(matched),skill=int('SKILL.md'in reads),target=int(bool(found)),target_call=found[0]if found else '',issue=issue,flags=len(t['order']),ordered=int(good),both_files=int(coord),rules=' '.join(rset),extra=' '.join(oth),reads=' '.join(reads),sent=t['sent'],digest=c['input_digest'],commands_in_order=json.dumps(ops,ensure_ascii=False))
    rows.append(r);groups[s,m,variant,i,ix].append(r);keys[tag]=r
assert len(rows)==300 and len(info)==420 and len(groups)==100
out('entries.csv',rows)
sets=[]
for key,g in sorted(groups.items()):
 assert len(g)==3 and len({(r['sent'],r['digest']) for r in g})==1
 a=g[0]
 sets.append(dict(series=a['series'],mode=a['mode'],subject=a['subject'],variant=a['variant'],stage=a['stage'],attempts=len(g),correct=sum(v['correct']for v in g),ordered=sum(v['ordered']for v in g),distinct_rules=len({v['rules']for v in g}),distinct_shape=len({(v['reads'],v['calls'],v['commands']) for v in g}),min_input=min(v['input']for v in g),max_input=max(v['input']for v in g),keys=' '.join(v['key']for v in g)))
out('triples.csv',sets)
for s,m,st in sorted({(v['series'],v['mode'],v['stage']) for v in rows}):
 q=[v for v in rows if (v['series'],v['mode'],v['stage'])==(s,m,st)]
 g=[v for v in sets if (v['series'],v['mode'],v['stage'])==(s,m,st)]
 print(s,m,st,'n',len(q),'sum correct/SKILL/target/ordered/plus two/zero commands',*[sum(v[k]for v in q)for k in ('correct','skill','target','ordered')],sum(v['ordered']*v['both_files']for v in q),sum(v['commands']==0 for v in q),'triples same rules/same shape/any ordered/all ordered',sum(v['distinct_rules']==1 for v in g),sum(v['distinct_shape']==1 for v in g),sum(v['ordered']>0 for v in g),sum(v['ordered']==3 for v in g),Counter(v['issue']for v in q))
print('issues',Counter(v['issue']for v in rows),'flags',sum(v['flags']for v in rows))
for i in sorted(p['alt']):
 q=[v for v in rows if v['subject']==i and v['series']==4 and v['mode']=='force']
 print(i,'ordered',sum(v['ordered']for v in q),'other rules',Counter(z for v in q for z in v['extra'].split()))
for i,j,k in [('32',1,2),('70',1,3),('70',1,2),('59',1,3)]:
 u,v=[f'4/{i}f{x}/A/2'for x in (j,k)]
 assert keys[u]['sent']==keys[v]['sent']and keys[u]['digest']==keys[v]['digest']
 print(u,v,'identical command/hash prefix',compare(info[u]['trace'],info[v]['trace']),'inputs',keys[u]['input'],keys[v]['input'])
y=[r for r in csvrows('pairs.csv')if r['scope']=='repeat_original']
for m in ('force','hint'):
 q=[r for r in y if r['mode']==m]
 print(m,'A,C,delta',sum(int(r['Aactual']) for r in q),sum(int(r['Bactual']) for r in q),-sum(int(r['saving'])for r in q))
for n,f in [('flag',lambda r:r['proper']=='False'),('other',lambda r:r['proper']=='True'and r['matched']=='False'),('matched',lambda r:r['matched']=='True')]:
 q=[r for r in y if r['mode']=='force' and f(r)]
 print(n,[r['pair']for r in q],'cost A',sum(int(r['Aactual'])for r in q),'C-A',-sum(int(r['saving'])for r in q))
print('wrong',[v['key']for v in rows if not v['correct']])
print('S4 hint 02 delta',[(r['pair'],-int(r['saving']))for r in y if r['pair'].startswith('02h')])
