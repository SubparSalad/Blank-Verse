import json,os
H=os.path.dirname(os.path.abspath(__file__)); r=lambda f:open(os.path.join(H,f),encoding='utf-8').read()
j=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
book=json.loads(r('pieces.json')); peaks=json.loads(r('peaks.json'))
ids=[x[0] for g in book for x in g['rows']]
assert len(ids)==len(set(ids))==34 and set(ids)==set(peaks), set(ids)^set(peaks)
o=os.path.join(H,'..','page'); assert all(os.path.exists(f'{o}/audio/{i}.mp3') for i in ids)
h=r('page.html').replace('/*BOOK*/',j(book)).replace('/*PEAKS*/',j(peaks))
open(o+'/index.html','w',encoding='utf-8').write(h); print(len(h),'—' in h)
