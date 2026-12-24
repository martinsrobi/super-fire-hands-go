# Publica o jogo com imagens e sons em arquivos separados (assets/), para caber na memória do iPad/iPhone.
import json,sys,os,base64,hashlib,re
src,out=sys.argv[1],sys.argv[2]
o=open(src,encoding='utf-8').read()
i=o.index('const DATA=');d,end=json.JSONDecoder().raw_decode(o,i+11)
head,tail=o[:i],o[end:]
if 'rel="icon"' not in head:head=head.replace('<link rel="apple-touch-icon"','<link rel="icon" href="icon-192.png"><link rel="apple-touch-icon"',1)
os.makedirs(os.path.join(out,'assets'),exist_ok=True)
used=set();total=0
EXT={'image/webp':'webp','image/png':'png','image/jpeg':'jpg','audio/mpeg':'mp3','image/gif':'gif','image/svg+xml':'svg'}
def save(raw,ext):
    global total
    name='assets/'+hashlib.sha1(raw).hexdigest()[:12]+'.'+ext
    p=os.path.join(out,name)
    if not os.path.exists(p):open(p,'wb').write(raw)
    used.add(name);total+=len(raw);return name
def walk(x):
    if isinstance(x,dict):return {k:walk(v) for k,v in x.items()}
    if isinstance(x,list):return [walk(v) for v in x]
    if isinstance(x,str) and x.startswith('data:') and ';base64,' in x[:60]:
        mime=x[5:x.index(';')];return save(base64.b64decode(x.split(',',1)[1]),EXT.get(mime,'bin'))
    return x
d=walk(d)
d['sounds']={k:(save(base64.b64decode(v),'mp3') if isinstance(v,str) and len(v)>200 and not v.startswith('assets/') else v) for k,v in d['sounds'].items()}
old="ac.decodeAudioData(Uint8Array.from(atob(DATA.sounds[key]),c=>c.charCodeAt(0)).buffer)"
new="(/^assets\\//.test(DATA.sounds[key])?fetch(DATA.sounds[key]).then(r=>r.arrayBuffer()):Promise.resolve(Uint8Array.from(atob(DATA.sounds[key]),c=>c.charCodeAt(0)).buffer)).then(b=>ac.decodeAudioData(b))"
assert tail.count(old)==1,'audio'
tail=tail.replace(old,new)
for f in os.listdir(os.path.join(out,'assets')):
    if 'assets/'+f not in used:os.remove(os.path.join(out,'assets',f))
json.dump(sorted(used),open(os.path.join(out,'assets','lista.json'),'w'))
html=head+'const DATA='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+tail
open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(html)
print('index.html',len(html.encode())//1024,'KB; assets',len(used),'arquivos',total//1024,'KB')
