# title.py <out folder> : the verse and the end card as see-through pictures (1920x1080), one for every frame from FA on. fin.py lays them over the film
import sys,os,math,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
out=sys.argv[1]; os.makedirs(out,exist_ok=True); FB='/tmp/claude-0/s/249187554767/scratchpad/fonts/'; CG=FB+'fontsource-cormorant-garamond-5.3.1/package/files/cormorant-garamond-latin-%s-normal.woff'; CZ=FB+'fontsource-cinzel-5.3.1/package/files/cinzel-latin-%s-normal.woff'; W,H=1920,1080
FA,FE=7236,7487                                                     # 241.2 s - 249.57 s
sm=lambda x:(lambda q:q*q*(3-2*q))(min(1,max(0,x)))
def line(txt,font,size,y,track=0.,col=(255,246,226)):
    """one line in the middle, with space between the letters"""
    f=ImageFont.truetype(font,size); ws=[f.getlength(c)+track*size for c in txt]; tot=sum(ws)-track*size; im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); x=(W-tot)/2
    if track==0: d.text((W/2,y),txt,font=f,fill=255,anchor='ms')
    else:
        for c,w in zip(txt,ws): d.text((x,y),c,font=f,fill=255,anchor='ls'); x+=w
    return im,col
VERSE=[line('For he shall give his angels charge over thee,',CG%600,76,190),line('to keep thee in all thy ways.',CG%600,76,280),line('PSALM 91:11',CZ%500,34,352,.22,(255,214,140))]
CARD=[line('Created with Claude Opus 5.6',CG%600,74,150),line('Effort: Extra + Ultracode',CG%600,58,236,0,(255,226,168)),line('Directed by DerekPK',CG%600,74,330),line('Music: “Your Light Still Shines”, made with Suno V6.1',CG%500,34,392,0,(214,220,232))]
yy,xx=np.mgrid[0:H,0:W]; DK=np.clip(1.06-(yy/H)/.50,0,1)**.8*np.clip(1.25-np.abs(xx/W-.5)*1.5,0,1)                   # soft darkness behind the words
def lay(L,k,t,t0):
    """k: how far each line has come in"""
    A=np.zeros((H,W)); C=np.zeros((H,W,3)); G=np.zeros((H,W))
    for i,(im,col) in enumerate(L):
        a=k(t,i); 
        if a<=0: continue
        m=np.asarray(im,float)/255*a; C=C*(1-m[...,None])+np.array(col,float)*m[...,None]; A=np.maximum(A,m)
    return A,C
n=0
for f in range(FA,FE):
    t=f/30; p=f'{out}/{f:05d}.png'
    v=lambda t,i:sm((t-241.25-.32*i)/.7)*(1-sm((t-245.75)/.45)); c=lambda t,i:sm((t-246.20-.18*i)/.55); A,C=lay(VERSE,v,t,241.2) if t<246.2 else lay(CARD,c,t,246.1); on=max(v(t,0),c(t,0) if t>=246.2 else 0); on=max(on,sm((t-241.4)/.6)*1. if t>241.9 else 0)
    glow=np.asarray(Image.fromarray((A*255).astype(np.uint8)).resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(7)).resize((W,H),Image.BICUBIC),float)/255*(.42+.06*math.sin(t*2.1)); sh=np.asarray(Image.fromarray((A*255).astype(np.uint8)).resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(3)).resize((W,H),Image.BICUBIC),float)/255
    dark=np.clip(.50*DK*on+.35*sh,0,.85); Ag=np.clip(glow*.55,0,1); a1=dark+Ag*(1-dark); c1=np.array((255,200,110.))*(Ag/np.maximum(a1,1e-4))[...,None]*(1.); a2=A+a1*(1-A); c2=(C+c1*(a1*(1-A))[...,None])/np.maximum(a2,1e-4)[...,None]
    Image.fromarray(np.concatenate([np.clip(c2,0,255),(a2*255)[...,None]],-1).astype(np.uint8),'RGBA').save(p,compress_level=1); n+=1
print(n,'pictures')
