# get.py uid8 ... : download free models by the first letters of their id into glb/, remember who made them
import sys,sqlite3,urllib.request,os,json,time
c=sqlite3.connect('m.db'); os.makedirs('glb',exist_ok=True); cr=json.load(open('credits.json')) if os.path.exists('credits.json') else {}
for a in sys.argv[1:]:
    r=c.execute('select u,d,name,lic,who,url,faces from m where u like ?',(a+'%',)).fetchone(); u,d,n,l,w,url,f=r; p=f'glb/{u[:8]}.glb'
    for k in range(8):
        if os.path.exists(p): break
        try: urllib.request.urlretrieve(f'https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/{d}/{u}.glb',p+'.tmp'); os.rename(p+'.tmp',p)
        except Exception as e: print('wait',u[:8],str(e)[:60],flush=True); time.sleep(20*(k+1))
    if not os.path.exists(p): continue
    cr[u[:8]]=dict(name=n,lic=l,who=w,url=url); print(u[:8],n[:40],l,w,f,os.path.getsize(p)>>20,'MB',flush=True); json.dump(cr,open('credits.json','w'),indent=1)
json.dump(cr,open('credits.json','w'),indent=1)
