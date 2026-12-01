import subprocess, os, shutil
from PIL import Image, ImageChops, ImageFilter
pages=['anim10','anim11','anim18','anim21','anim26','anim28','anim29','anim3','anim31','anim34','anim38','anim43','anim45','anim49','anim51','anim6','anim7','anim9']
def shot(p):
    n=int(p[4:])
    if n==17: return 's01'
    if n==18: return 's02'
    if n==19: return 's03'
    if 2<=n<=7: return 's%02d'%(n+2)
    if n==8: return 's10a'
    if n==9: return 's10b'
    if 10<=n<=16: return 's%02d'%(n+1)
    if n in (20,21): return 's%02d'%(n-2)
    if 22<=n<=50: return 's%02d'%(n-2)
    return 's%02d'%(n-2)
for p in pages:
    sh=shot(p); v='inter/%s.mp4'%sh
    N=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',v]).strip())
    m=int(N*.7); out='ra_'+p
    shutil.rmtree(out,ignore_errors=True)
    subprocess.run(['timeout','300','python3','renderanim.py',p+'.html',out,'%d,%d'%(m,m)],capture_output=True)
    f='%s/f%04d.png'%(out,m)
    if not os.path.exists(f): print(p,sh,'render failed'); continue
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',v,'-vf','select=eq(n\\,%d)'%m,'-frames:v','1','audit/ra_%s.png'%p])
    a=Image.open(f).convert('RGB').resize((480,270)).filter(ImageFilter.GaussianBlur(1.5)); b=Image.open('audit/ra_%s.png'%p).convert('RGB').resize((480,270)).filter(ImageFilter.GaussianBlur(1.5))
    d=ImageChops.difference(a,b).convert('L'); h=d.histogram(); tot=sum(h); acc=0; p999=0
    for i in range(255,-1,-1):
        acc+=h[i]
        if acc>tot*.002: p999=i; break
    bb=d.point(lambda x:255 if x>40 else 0).getbbox()
    print(p,sh,'frame',m,'max',max(i for i in range(256) if h[i]),'p99.8',p999,'bigdiff-bbox',bb,flush=True)
    shutil.copy(f,'audit/fresh_%s.png'%p); shutil.rmtree(out,ignore_errors=True)
