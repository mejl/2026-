import sys; sys.path.insert(0,'/home/user/2026-/derekpk-shorts/06-angel/3d'); import kit; from kit import *
w,h,smp=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); import time; t0=time.time()
s=reset('stierberg_sunrise',1.0,rad(float(sys.argv[5]) if len(sys.argv)>5 else 0)); car=Car(); cam=Cam(); ground(-60,160); forest(-60,160); flakes(-20,60); print('built',time.time()-t0)
import bpy; print('mem objs',len(bpy.data.objects))
for f in range(0,3): F[0]=f; t=f/30; car.set(t,(t*20,-1.9,0)); cam.set(t,(t*20+6.3,.6,.75),(t*20+.3,-1.8,1.0),32,f=2.0,focus=5.4)
linear(); render(sys.argv[1],[1],w,h,smp)
