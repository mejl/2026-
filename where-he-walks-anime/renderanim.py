# usage: python3 renderanim.py page.html outdir N        -> renders frames 0..N-1 (a single number is a COUNT)
#        python3 renderanim.py page.html outdir 5,6,7    -> renders exactly these frames (one frame: 7,7)
import sys, os, base64, time
from playwright.sync_api import sync_playwright
page_file, outdir = sys.argv[1], sys.argv[2]; frames=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 and ',' in sys.argv[3] else list(range(int(sys.argv[3]) if len(sys.argv)>3 else 120))
os.makedirs(outdir, exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if os.path.exists('/opt/pw-browsers/chromium') else p.chromium.launch(); pg=b.new_page(viewport={'width':1920,'height':1080})
    msgs=[]; pg.on('console', lambda m: msgs.append(m.text)); pg.on('pageerror', lambda e: msgs.append('ERR '+str(e)))
    pg.goto('file://'+os.path.abspath(page_file)); pg.wait_for_function('window.READY===true', timeout=120000)
    t0=time.time()
    for i in frames:
        d=pg.evaluate(f'renderFrame({i})'); open(f'{outdir}/f{i:04d}.png','wb').write(base64.b64decode(d.split(',')[1]))
    print('frames',len(frames),'sec/frame',round((time.time()-t0)/max(1,len(frames)),2)); print('\n'.join(msgs[:10])); b.close()
