# writes safe_page/clips.json from safe/have.json (only clips that still belong to finished pictures) and prints which files are new for the page
import json,os
h=json.load(open('safe/have.json')); up=set(json.load(open('safe/uploaded.json'))) if os.path.exists('safe/uploaded.json') else set(); K=sorted(h); C=[]
for k in K:
    a,b=int(k[2:7]),int(k[8:13])
    if any(int(q[2:7])<=a and b<=int(q[8:13]) and q!=k for q in K): continue      # a longer clip holds the same pictures
    C.append(dict(file='clips/'+k,first=a,last=b))
json.dump(C,open('safe_page/clips.json','w'),indent=0); now=[f"{c['file'][6:]}@{h[c['file'][6:]]}" for c in C]
new=[q for q in now if q not in up]; s=0
for q in new: z=os.path.getsize('safe/'+q.split('@')[0]); s+=z; print(q.split('@')[0],round(z/1e6,1),'MB, sum',round(s/1048576,1),'MiB')
print('to remove on the page:',sorted({q.split('@')[0] for q in up}-{q.split('@')[0] for q in now})); json.dump(now,open('safe/uploaded_next.json','w')); print('after publishing: mv safe/uploaded_next.json safe/uploaded.json')
