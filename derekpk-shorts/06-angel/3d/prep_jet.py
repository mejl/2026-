# the jet gets its own made-up airline (red and gold, "GRACE AIR") instead of a real one. ASSETS folder: needs t/jet/Image_0.png saved from the model -> lib/jet.png
import numpy as np; from PIL import Image,ImageDraw,ImageFont
im=Image.open('t/jet/Image_0.png').convert('RGB'); d=ImageDraw.Draw(im); px=im.load(); blue=px[600,845]; green=px[600,792]; tb=px[668,168]; tg=px[712,150]
d.rectangle((664,820,776,842),fill=blue); d.rectangle((388,783,450,798),fill=green); d.rectangle((256,962,368,984),fill=blue); d.rectangle((576,927,640,943),fill=green)
for x0,x1 in ((640,803),(812,970)):
    a=np.asarray(im).copy(); r=a[146:297,x0:x1].astype(int); bl=(abs(r-np.array(tb)).sum(2)<60); gr=(abs(r-np.array(tg)).sum(2)<60)
q=ImageDraw.Draw(im); q.polygon([(640,146),(725,146),(781,208),(800,292),(770,296)],fill=blue); q.polygon([(970,146),(884,146),(830,208),(808,292),(842,296)],fill=blue)
a=np.asarray(im).astype(np.float32); B=np.array(blue,np.float32); G=np.array(green,np.float32); lum=a.mean(2)
isb=(a[...,2]>a[...,0]*1.7)&(a[...,2]>110)&(a[...,2]-a[...,0]>70); isg=(a[...,1]>a[...,0]*1.5)&(a[...,1]>a[...,2]*1.5)&(a[...,1]>90)
o=a.copy(); o[isb]=np.array([176,14,20])*(lum[isb]/B.mean())[:,None].clip(.5,1.25); o[isg]=np.array([232,165,48])*(lum[isg]/G.mean())[:,None].clip(.5,1.2); im=Image.fromarray(o.clip(0,255).astype(np.uint8))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
def word(x,y,t,s=22):
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s); w=Image.new('L',(260,40)); ImageDraw.Draw(w).text((130,20),t,font=f,fill=255,anchor='mm'); w=w.transpose(Image.FLIP_TOP_BOTTOM); im.paste((255,250,240),(x-130,y-20),w)
word(720,832,'GRACE AIR'); word(312,973,'GRACE AIR')
import math
for cx,cy in ((735,190),(872,190)):
    p=[(cx+(20 if i%2==0 else 6)*math.sin(i*math.pi/4),cy-(20 if i%2==0 else 6)*math.cos(i*math.pi/4)) for i in range(8)]; ImageDraw.Draw(im).polygon(p,fill=(240,190,80))
ImageDraw.Draw(im).rectangle((236,240,450,270),fill=(232,232,232)); im.save('lib/jet.png')
# the rough grey tile (flaps beside the wheels) becomes smooth painted metal, it is seen from close by in the angel's memory
from PIL import Image,ImageFilter
b=Image.open('lib/jet.png').convert('RGB'); k=b.size[0]//1024; box=(128*k,0,256*k,128*k); t=b.crop(box); b.paste(Image.blend(t.filter(ImageFilter.GaussianBlur(9*k)),t.filter(ImageFilter.GaussianBlur(k)),.06).point(lambda v:int(v*1.18)),box); b.save('lib/jet.png')
