# sheet.py <out.jpg> <cols> <cell w> <file...> : contact sheet with names
import sys
from PIL import Image,ImageDraw
out,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[]
for p in sys.argv[4:]:
    try: im=Image.open(p).convert('RGB'); im=im.resize((w,round(im.height*w/im.width)),3); ImageDraw.Draw(im).text((4,2),p.split('/')[-1][:-4],fill=(255,60,60)); L.append(im)
    except Exception as e: print(p,e)
h=max(i.height for i in L); W=Image.new('RGB',(c*w,((len(L)+c-1)//c)*h)); [W.paste(im,(i%c*w,i//c*h)) for i,im in enumerate(L)]; W.save(out,quality=92); print(W.size)
