# fin.py <pictures> <out.mp4> <first frame> <end frame> [crf]: pictures in between (RIFE), 1920x1080, film look, verse and end card (title.py), sound (sound.py)
import sys,os,subprocess,numpy as np; from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); R,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); crf=sys.argv[5] if len(sys.argv)>5 else '19'; TW=R.rstrip('/')+'_tw'; os.makedirs(TW,exist_ok=True); SONG=os.environ.get('SONG','/tmp/claude-0/s/249187554767/scratchpad/angel3d/song2/mix.wav')
have=lambda f:f'{R}/{f:05d}.jpg' if os.path.exists(f'{R}/{f:05d}.jpg') else None; load=lambda p:np.array(Image.open(p).convert('RGB')); L=[]
for f in range(a,b):
    p=have(f)
    if not p:
        p=f'{TW}/{f:05d}.jpg'
        u,v=have(f-1),have(f+1); mt=os.path.getmtime
        if not u or not v: print('missing',f); p=L[-1] if L else None
        elif not os.path.exists(p) or mt(p)<max(mt(u),mt(v)):          # also made anew when a neighbour is newer
            from tween import tween
            z,e,t=tween(load(u),load(v),why=True); Image.fromarray(z).save(p,quality=96); open(TW+'/score.txt','a').write(f'{f} {e:.2f} {t:.2f}\n')      # high score = torn, see hard.py
    L.append(p)
if '--only' in sys.argv: sys.exit()
TT=os.environ.get('TT','/tmp/claude-0/s/249187554767/scratchpad/3d/tt3'); T0=7188; ti=['-framerate','30','-start_number',str(max(a,T0)),'-itsoffset',str(max(0,T0-a)/30),'-i',TT+'/%05d.png'] if b>T0 and os.path.exists(f'{TT}/{T0:05d}.png') else []; tail='format=yuv420p[v]' if not ti else "format=yuv420p[v0];[2:v]format=rgba[tt];[v0][tt]overlay=eof_action=pass:format=auto,format=yuv420p[v]"
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-ss',str(a/30),'-t',str((b-a)/30),'-i',SONG,*ti,'-filter_complex',"[0:v]scale=1920:1080:flags=lanczos,format=gbrp,unsharp=5:5:0.38:5:5:0,format=gbrp,split[x][y];[y]scale=480:270,format=gbrp,curves=all='0/0 0.62/0 0.85/0.55 1/1',gblur=sigma=9,scale=1920:1080:flags=bicubic,format=gbrp[g];[x]format=gbrp[x2];[x2][g]blend=all_mode=screen:all_opacity=0.42,format=gbrp,curves=r='0/0.012 0.25/0.245 0.5/0.512 0.75/0.77 1/0.995':g='0/0.014 0.25/0.243 0.5/0.505 0.75/0.762 1/0.99':b='0/0.030 0.25/0.255 0.5/0.492 0.75/0.752 1/0.985',format=yuv444p,eq=saturation=1.10:contrast=1.03,vignette=angle=0.30:mode=forward,noise=alls=3:allf=t,"+tail,'-map','[v]','-map','1:a','-c:v','libx264','-preset','slow','-g','60','-crf',crf,'-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
for p in L: w.stdin.write(open(p,'rb').read())
w.stdin.close(); w.wait(); print('done',out,os.path.getsize(out)>>20,'MB')
