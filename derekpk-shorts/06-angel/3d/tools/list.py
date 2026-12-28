"""list.py <out> <cols> <cell w> <frame numbers...> : a sheet of finished pictures"""
import sys,os
from PIL import Image,ImageDraw
out,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=[int(a) for a in sys.argv[4:]]; h=w*9//16; W=Image.new('RGB',(c*w,-(-len(F)//c)*h))
for i,n in enumerate(F):
    f=f'r/{n:05d}.jpg'
    if not os.path.exists(f): f=f'r_hw27/{n:05d}.jpg'
    if os.path.exists(f): im=Image.open(f).resize((w,h),3); ImageDraw.Draw(im).text((6,6),str(n),fill=(255,0,0)); W.paste(im,(i%c*w,i//c*h))
W.save(out)
