import sys; from PIL import Image
out,cols,w,*fs=sys.argv[1:]; cols=int(cols); w=int(w); I=[Image.open(f).convert('RGB') for f in fs]; h=w*4//3
c=Image.new('RGB',(cols*w,-(-len(I)//cols)*h))
for k,i in enumerate(I): c.paste(i.resize((w,h),Image.LANCZOS),(k%cols*w,k//cols*h))
c.save(out,quality=90)
