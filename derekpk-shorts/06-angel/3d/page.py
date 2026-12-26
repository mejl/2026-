# page.py <film.mp4> <page folder> <file name> <about> <poster.jpg>: cuts a finished film into real MP4 pieces under 30 MB (picture) + one sound piece for the private page. index.html copies them into ONE new MP4, no quality lost
import sys,os,json,hashlib,subprocess,shutil
film,out,name,about,poster=sys.argv[1:6]; P=29.5e6; os.makedirs(out,exist_ok=True); run=lambda *a:subprocess.run(a,check=True,capture_output=True,text=True).stdout
pk=[l.split(',') for l in run('ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,size,flags','-of','csv=p=0',film).split()]; key=[i for i,p in enumerate(pk) if 'K' in p[2]]; size=[int(p[1]) for p in pk]
cuts=[]; a=0
for k,n in zip(key[1:]+[len(pk)],key):           # n = start of a group of pictures, k = its end; a new piece begins where the next group would make it too big
    if sum(size[a:k])>P: assert n>a,'one group of pictures alone is too big'; cuts.append(n); a=n
tag=hashlib.sha256(open(film,'rb').read()).hexdigest()[:6]; pre=os.path.join(out,f'picture-{tag}-')
run('ffmpeg','-v','error','-y','-i',film,'-map','0:v','-c','copy','-f','segment','-segment_frames',','.join(map(str,cuts)) or str(len(pk)+1),'-reset_timestamps','1','-segment_format_options','movflags=+faststart',pre+'%02d.mp4'); snd=os.path.join(out,f'sound-{tag}.mp4'); run('ffmpeg','-v','error','-y','-i',film,'-map','0:a','-c','copy','-movflags','+faststart',snd)
def info(f,**k): b=open(f,'rb').read(); return dict(file=os.path.basename(f),size=len(b),sha256=hashlib.sha256(b).hexdigest(),**k)
st=[0]+cuts; parts=[info(pre+f'{i:02d}.mp4',start=s/30,frames=e-s) for i,(s,e) in enumerate(zip(st,cuts+[len(pk)]))]; snd=info(snd); s=round(len(pk)/30)
json.dump(dict(name=name,about=about,length=f'{int(s//60)}:{int(s%60):02d} minutes',frames=len(pk),size=sum(p['size'] for p in parts)+snd['size'],parts=parts,sound=snd),open(os.path.join(out,'film.json'),'w'),indent=1); shutil.copy(poster,os.path.join(out,'poster.jpg')); print(len(parts),'pieces',[(p['file'],p['size'],p['frames']) for p in parts],snd['size'])
