# usage: python3 sheet.py <shot> [step_s]  -> audit/<shot>_sheetN.png: frames every step_s seconds (default .5), 4 per sheet at 960x540,
# each labelled with its time in the song. For the audit (HANDOVER.md section 4).
import sys, subprocess, csv
from PIL import Image, ImageDraw
shot=sys.argv[1]; step=float(sys.argv[2]) if len(sys.argv)>2 else .5
row=[r for r in csv.DictReader(open('shots.csv')) if r['shot']==shot][0]; N=int(row['frames']); t0=float(row['start_s'])
fr=sorted(set([min(N-1,int(round(k*step*24))) for k in range(int(N/24/step)+1)]+[N-1]))
imgs=[]
for f in fr:
    out=f'audit/{shot}_f{f:04d}.jpg'; subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'inter/{shot}.mp4','-vf',f'select=eq(n\\,{f})','-frames:v','1','-q:v','3',out]); imgs.append((f,out))
for s in range(0,len(imgs),4):
    c=Image.new('RGB',(1920,1080)); d=ImageDraw.Draw(c)
    for k,(f,p) in enumerate(imgs[s:s+4]):
        x=(k%2)*960; y=(k//2)*540; c.paste(Image.open(p).resize((960,540)),(x,y)); t=t0+f/24; d.rectangle([x,y,x+150,y+22],fill=(0,0,0)); d.text((x+5,y+5),f'{shot} f{f} {int(t//60)}:{t%60:05.2f}',fill=(255,255,0))
    c.save(f'audit/{shot}_sheet{s//4}.jpg',quality=90)
print(shot, len(imgs), 'frames ->', (len(imgs)+3)//4, 'sheets')
import os
# keep the full-size frames only when asked (KEEP=1), for zooming in; otherwise delete them
if os.environ.get('KEEP')!='1':
    [os.remove(p) for _,p in imgs]
