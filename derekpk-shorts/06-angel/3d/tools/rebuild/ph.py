# ph.py hdri|tex|model name res ... : Poly Haven (CC0)
import sys,json,urllib.request,os
H={'User-Agent':'Mozilla/5.0'}; k,res=sys.argv[1],sys.argv[2]
def j(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30))
def g(u,p):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p):
        with urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=100) as r: open(p,'wb').write(r.read())
for n in sys.argv[3:]:
    f=j('https://api.polyhaven.com/files/'+n)
    if k=='hdri': g(f['hdri'][res]['hdr']['url'],f'ph/{n}.hdr'); print(n,os.path.getsize(f'ph/{n}.hdr')>>20,'MB')
    elif k=='tex':
        for m in f:
            if m in('Diffuse','nor_gl','Rough','Displacement') and res in f[m]: g(f[m][res]['jpg']['url'],f'ph/{n}/{m}.jpg')
        print(n,os.listdir(f'ph/{n}'))
    else:
        b=f['blend'][res]['blend']; g(b['url'],f'ph/{n}/{n}.blend')
        for q,v in b.get('include',{}).items(): g(v['url'],f'ph/{n}/{q}')
        print(n,os.path.getsize(f'ph/{n}/{n}.blend')>>20,'MB',len(b.get('include',{})))
