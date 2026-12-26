# sound_events.py: what is heard when. Read by sound.py. Times are film seconds
FX=.46; VOICE=-3.5; GAIN=1.8; CH_IN=[(223.70,227.75)]; H2=.90525/2; hb=lambda n:.5445+H2*n; beats=lambda a,b,st=1:[hb(n) for n in range(0,560,st) if a<=hb(n)<b]
def syn_piano(low=1.): 
    t=T(3.2); x=0
    for k,f in enumerate((55,58.3,82.4,87.3,110,155.6,164.8,233,311,329.6,466,622)): f=f*low; x=x+sum(np.sin(2*np.pi*f*h*(1+.0004*h*h)*t+k*h)/h**1.1 for h in range(1,7))*np.exp(-t*(1.3+f/500))*np.clip((t-.004*k)/.003,0,1)
    return norm(x)
def syn_clang(f=210,d=2.6): t=T(d); return norm(sum(np.sin(2*np.pi*f*r*t+r)*np.exp(-t*(1.4+r*.5))/r**.4 for r in (1,2.32,3.86,5.1,6.7,8.4)))
def rumble(a,b,db,f=130,w=.45,wob=5.,pan=0,pan1=None): d=b-a; q=T(d); put(a,norm(sweepnoise(d,lambda u:f*(1+.25*np.sin(u*d*2*np.pi*.7)),1.)*(1-w*.5+w*.5*np.sin(2*np.pi*wob*q)))*np.clip(q/.5,0,1)*np.clip((d-q)/.25,0,1),db,pan,pan1)
def bed(a,b,x,db,fi=.8,fo=.8): q=np.arange(len(x))/SR; d=len(x)/SR; put(a,x*np.clip(q/fi,0,1)*np.clip((d-q)/fo,0,1),db,rev=0)
piano=syn_piano(); clang=syn_clang(); drive=lambda d,f0,f1:norm(sum(np.sin(2*np.pi*np.cumsum(np.interp(T(d),(0,d),(f0*k,f1*k)))/SR)/k**1.3 for k in (1,2,3,5))*.5+bp(ns(d),120,900)*.6)*np.clip((d-T(d))/.5,0,1)*np.clip(T(d)/.1,0,1)
# ---- home 0 - 6
put(2.36,syn_shimmer(2.6),-5,0,rev=.6); whoosh(3.02,-3,-.2,.1,d=.9,f0=500,f1=2600); put(3.02,syn_boom(.8,85,45),-1,0); put(3.05,syn_flap(2,.26),-4,.1); put(3.62,drive(2.4,120,420),-9,-.2,.9); put(3.66,norm(bp(ns(1.3),800,5000)*np.exp(-T(1.3)*2.2)),-9,-.1,.4)
fallwhistle(5.07,-4,0,.8); crash(5.07,4,0,1.8,'stone',4); put(5.07,clang,3,0,rev=.4); put(5.09,syn_clang(143,3.),0,0,rev=.4); crash(5.62,-5,0,.6,'stone',0)
# ---- forest 6 - 38.8
put(6.,drive(3.,260,300),-15,0); whoosh(8.95,-8,0,0,d=1.4)
# trees that go down like dominoes, one on every half beat (the last one alone, seen through the back window)
for i,(q,p) in enumerate(zip(E['f_tree'],(-.5,.5,-.4,.5,-.3,.4,-.4,.4,-.2,.3,-.3,.1))):
    one=i==len(E['f_tree'])-1; k=0 if one or i==0 else -4-3.*(i<5)
    if one or i==0: put(q-1.05,smp('metalwood/wood_squeak_01',.45),-5,p)
    put(q-.45,smp(f'metalwood/wood_cracking_0{1+i%4}',.6+.04*i),-2+k*.5,p); whoosh(q-.05,-4+k*.5,p,p,d=.6,f0=200,f1=900); crash(q,2.5 if one else -4.+.9*i if i<6 else 1.+.4*(i-6),p,1.4,'wood',2 if not one else 3)
rumble(14.5,E['f_burst'][0],-1,105,.6,3.2,.7,0); whoosh(15.6,-3,.8,-.5,d=1.1,f0=90,f1=420); [put(q,syn_boom(.6,80,45),-4,0) for q in beats(16.,21.2,2)]
crash(E['f_burst'][0],5,0,2.2,'snow',4.5); put(E['f_burst'][0],norm(sweepnoise(1.8,K((0,3000),(1,500)),1.,lambda u:np.exp(-u*3.2))),1,0,rev=.3)
D_=E['f_drop']; fallwhistle(D_[0],-3,.2,1.1)
for i,(q,m,b,p) in enumerate(zip(D_,('wood','metal','stone','metal','metal','metal','wood','glass','wood','metal'),(1.3,1.1,1.1,1.1,1.0,2.0,1.2,1.2,1.2,1.4),(-.3,.4,-.6,.6,0,-.2,.5,-.4,-.3,.2))):
    crash(q,2.5,p,b,m,3 if b>1.15 else 1.8)
    if i in (0,6,8): put(q,syn_piano((1,1.12,.89)[(0,6,8).index(i)]),3.5,p,rev=.35)
    if i in (1,3,4,5): put(q,syn_clang((330,520,240,96)[(1,3,4,5).index(i)],1.6+1.0*(i==5)),0,p)
    if i==7: [put(q+.05+.09*j,smp(f'glass_0{j+1}',.9),0,p+.1*j) for j in range(5)]
    if i==9: put(q,clang,2.5,p)
put(30.7,syn_jingle(5.6),-9,-.6,.8,rev=.3); whoosh(32.6,-3,-.3,.3,d=1.3,f0=200,f1=1300); q=E['f_sleigh'][0]; crash(q,3,.1,1.3,'wood',3); put(q+.02,smp('metalwood/metal_falling_01',.8),-5,.2); crash(E['f_sleigh'][1],-2,.1,.7,'snow',1); whoosh(35.4,-1,.1,.7,d=1.2,f0=300,f1=2400); put(36.45,syn_jingle(2.2),-7,-.3,.2); whoosh(38.02,2.5,-.2,.6,d=1.4,f0=240,f1=2000); put(37.95,syn_boom(.7,70,40),-5,0)
# ---- the open road 38.8 - 78.1
truck=lambda d,s=1.:norm(np.tanh(sum(sum(np.sin(2*np.pi*f*s*k*T(d))/k**.7 for k in range(1,10)) for f in (185,233,277))*.3)*np.clip(T(d)/.03,0,1)*np.clip((d-T(d))/.1,0,1))
put(39.2,truck(.35),-3,-.1,rev=.3); put(39.7,truck(1.1),0,-.1,0,rev=.3); put(40.0,norm(sweepnoise(1.1,K((0,1500),(.5,1900),(1,1200)),.16,ad(.1,.3))),-6,-.2)
q=E['h_over'][0]; put(40.9,norm(np.interp(np.linspace(0,1,int(1.2*SR)),np.linspace(0,1,int(.9*SR)),truck(.9,.42))),-3,0,rev=.4); put(q,syn_whoosh(3.0,70,420,.5),4,-.2,.3,at=1.5,duck=2.5); put(q-1.4,syn_boom(1.4,60,30,2.),1); put(q+.0,syn_boom(1.8,70,28,2.),3); [put(41.2+.55*i,smp('metalwood/wood_cracking_02',.35),-4,.2*(-1)**i,rev=.4) for i in range(5)]
crash(44.15,4,-.2,1.7,'metal',4)
for i,q in enumerate(beats(44.4,46.9,1)): p=.5*(-1)**i; crash(q,-1 if i%2 else 1.5,p,.8,'wood',1.2); put(q,smp('metalwood/wood_hit_04',.5),2,p); whoosh(q+.22,-7,p,-p,d=.4)
q=E['h_jet'][0]; put(q,syn_jet(4.6,.48),7,0,0,at=4.6*.48,duck=4.5,rev=.3); put(q+.08,syn_boom(2.2,60,26,1.6),4); put(q-1.6,norm(sum(np.sin(2*np.pi*np.cumsum(np.interp(T(2.4),(0,1.55,1.75,2.4),(f,f*1.04,f*.80,f*.70)))/SR) for f in (2350,2420,4710)))*np.clip(T(2.4)/1.5,0,1)**2*np.clip((2.4-T(2.4))/.5,0,1),-7,-.2,.4)
q=E['h_train'][0]; put(52.35,syn_horn(2.6,.92),2.5,.6,-.3,rev=.35); crash(q,3.5,0,1.6,'snow',3.5)
keys_pan=lambda i:float(np.interp(i,(0,12,18,28),(.8,.5,-.2,-.9)))
# the crossing is seen from the start now: its bell rings, the engine puffs closer and rolls past
[put(52.22+i*.246,norm(syn_ping(1480,.42)+.6*syn_ping(1975,.42)),-15+1.2*min(i,5),.35,.25,rev=.22) for i in range(13)]; [put(52.3+i*.118,bp(ns(.13),180,2600)*np.exp(-T(.13)*26),-21+.8*min(i,16)-1.6*max(0,i-19),keys_pan(i),rev=.15) for i in range(29)]
for i in range(10): put(q+.07+.115*i*(1.0),smp('metalwood/metal_hit_03',.45),1.5-.55*i,.4*(-1)**i); put(q+.10+.115*i,syn_boom(.3,95,60,9),1.5-.55*i,0)
put(q,norm(sweepnoise(1.8,K((0,420),(1,260)),1.2,lambda u:np.clip(u/.05,0,1)*(1-u)**1.2)),2,.6,-.7)
for i,q in enumerate(E['h_met']): p=.65*(-1)**i; b=1.35 if i%4==0 else .95; put(q,syn_whoosh(.55,350,1500,.85),-3.5,p*1.2,p,at=.47); crash(q,1.8+(.8 if i%4==0 else -.4),p,b,'stone',1.6 if i%2==0 else 1.); put(q+.02,norm(bp(ns(.9),500,4500)*np.exp(-T(.9)*4.5)),-6,p)
put(63.7,syn_theremin(4.7,430,5.2,.09),-6,.3,-.2,rev=.5); put(64.9,norm(sum(np.sin(2*np.pi*f*T(3.5)*(1+.0)+np.sin(2*np.pi*7*T(3.5))) for f in (92,138.5,184.4)))*np.clip(T(3.5)/.3,0,1)*np.clip((3.5-T(3.5))/.12,0,1),0,0); put(64.88,smp('scifi/teleport_02',.8),-3,0); whoosh(66.9,-4,-.8,.8,d=1.4); put(68.2,smp('scifi/retro_laser_02',1.),-5,.2)
q=E['h_ufo'][1]; crash(q,3,0,1.2,'snow',3); put(q+.03,smp('spring_05',.8),0,.1); put(q+.34,smp('spring_05',.9),-6,.1)
w=syn_wind(9.0,330,.9,.42)+.7*bp(ns(9.0),None,120)/.4*.1; bed(69.2,78.2,norm(w),3.2,1.0,1.); [crash(q,0,p,1.,m,1.4) for q,p,m in ((70.13,-.6,'wood'),(71.04,.5,'metal'),(71.94,-.4,'wood'),(72.85,.6,'glass'),(73.3,.1,'metal'))]; put(70.55,syn_moo(1.6,125),1,-.8,.7,rev=.35); put(72.25,syn_moo(1.3,150),0,.8,-.6,rev=.35); put(77.52,syn_moo(1.0,112),1.5,-.5,inn=True,rev=.05); put(71.5,piano,-3,.6)
# ---- the old town 78.1 - 114.9
for i,q in enumerate(beats(80.9,98.6)): near=float(np.interp(q,(80.9,84,86,97,98.6),(-9,-1,1.8,1.5,-5))); put(q,syn_boom(.8,78,36,5.),near,.15*(-1)**i,duck=1.2 if near>0 else 0); put(q+.01,syn_crunch(.3),near-9,.2*(-1)**i)
put(82.0,syn_roar(1.5,70),-7,.1,rev=.6); put(87.1,syn_roar(2.5,52),6,0,rev=.5,duck=4); put(87.12,smp('creature/monster_07',.55),3,0,rev=.4); put(87.1,smp('creature/roar_02',.45),3,0,rev=.4)
# icicles as long as a car that smash on the road, one on every half beat
for i,q in enumerate(E['t_ice']):
    p=(-.35,.3,-.5,.45,-.25,.2)[i%6]; whoosh(q-.04,-7,p,p,d=.45,f0=700,f1=2600); put(q,smp(f'sfx2/sfx100v2_glass_0{1+i%6}',.62+.05*(i%4)),1.5,p,rev=.3); put(q+.035,smp(f'sfx2/sfx100v2_glass_0{1+(i+2)%6}',.9),-3,p,rev=.3); put(q,syn_boom(.45,85,45),-3,p); put(q+.10,syn_shimmer(.7),-15,p)
put(108.30,syn_shimmer(1.6),-13,.2,rev=.5)                  # the feather lands beside the child
for i,q in enumerate(E['t_snap']): whoosh(q-.03,-2,.2,-.1,d=.4,f0=200,f1=1200); put(q,smp('metalwood/wood_slam_04',.7),4,0,duck=1.5); put(q,smp('metalwood/wood_hit_04',.8),1,0); put(q+.08,syn_roar(.7,75),-3,0)
rumble(95.0,98.6,0,120,.6,3.,.8,-.5); [crash(q,0,p,.9,'snow',1) for q,p in ((95.6,.6),(96.3,0),(97.2,-.4))]; put(97.6,syn_roar(1.,66),-2,-.2,rev=.5)
put(99.3,syn_crunch(1.2),-9,0); put(101.15,syn_shimmer(3.6),-10,0,rev=.8); put(104.8,syn_wind(8.5,300,.3,.2)*np.clip(T(8.5)/2,0,1)*np.clip((8.5-T(8.5))/2,0,1),-19,0); put(110.7,smp('creature/monster_04',.7),-12,.3); put(113.9,syn_roar(1.1,60),2.5,0,rev=.5,duck=2)
# ---- the bridge 114.9 - 152.5
sea=syn_wind(37.,620,.7,.17); bed(114.9,151.9,sea,-8.5,.6,.4); rumble(115.4,145.6,-6,95,.5,2.4)
r_=np.random.default_rng(3); big_=[E[k][0] for k in ('s_sh','s_wh','s_sub','s_duk','s_top')]+E['s_ten']
for i,q in enumerate(beats(115.9,145.4)):
    if min(abs(q-x) for x in big_)<.3: continue
    crash(q,-3.2 if i%2 else -.8,float(r_.uniform(-.6,.6)),.8,'stone',.8 if i%2 else 1.4)
    if i%4==1: put(q+.7,smp(f'water/splash_{int(r_.integers(1,9)):02d}',.55),-5,float(r_.uniform(-.8,.8)),rev=.3)
q=E['s_sh'][0]; splash(q-1.15,3,-.7); put(q-1.0,syn_roar(1.8,58),2,-.5,.4,rev=.4); whoosh(q,2,-.7,.7,d=1.2,f0=140,f1=900,duck=3); put(q+.02,smp('metalwood/wood_slam_04',.6),2,0); splash(q+1.35,3.5,.7)
put(126.35,syn_whale(2.3,240),-4,-.5,inn=True,rev=.4); q=E['s_wh'][0]; put(q-1.5,syn_whale(1.6,190),0,.2,rev=.5); splash(q,5,0,.42,5); crash(q,5,0,2.4,'stone',0); splash(q+.5,1,.5,.6,0)
for i,q in enumerate(E['s_can']): p=(-.6,-.3,-.7,-.4)[i]; put(q-.42,smp(('bang/cannon_01','bang/cannon_02','bang/cannon_04','bang/cannon_02')[i],.75),4,p,rev=.4,duck=2); put(q-.42,syn_boom(.8,100,42),2,p); put(q-.2,syn_whoosh(.34,900,2600,.6),-2,p,-p); crash(q,0,-p,.9,('stone','water','stone','wood')[i],1)
for i,q in enumerate(E['s_ten']): p=.6*(-1)**(i+1); whoosh(q-.05,1,p*1.3,0,d=.8,f0=110,f1=700); put(q,smp('water/slime_10',.6),3,p*.5); crash(q,3.5,p*.4,1.6,'stone',3.5); splash(q+.1,-2,p)
q=E['s_sub'][0]; crash(q,4,-.1,1.8,'metal',4); put(q,syn_clang(88,3.),2,-.1,rev=.4); splash(q+.08,1,.2); [put(q+.75+.9*i,syn_ping(1180),-3-2*i,-.2,rev=.8) for i in range(2)]
q=E['s_duk'][0]; put(q-.9,syn_quack(.36,560),1,.7,.4,rev=.25); put(q-.45,syn_quack(.36,560),2,.5,.2,rev=.25); splash(q,2.5,.2,.6,2.5); put(q+.05,smp('spring_01',.7),-2,.1); put(q+.45,syn_quack(.5,430),2.5,0,-.4,rev=.25)
q=E['s_top'][0]; put(q-2.93,smp('metalwood/wood_squeak_01',.22),0,-.3,rev=.5); put(q-2.13,smp('metalwood/metal_open_01',.35),0,-.2,rev=.5); put(q-1.03,syn_whoosh(1.1,90,600,.93),1,0,at=.1); crash(q,6,0,2.6,'metal',5.5); put(q,syn_clang(70,3.4),4,0,rev=.4); crash(q+.45,2,.3,1.2,'stone',1); splash(q+.6,2,-.4,.5,0)
put(145.85,drive(.9,300,900),-4,-.3,.2); put(146.27,syn_whoosh(3.0,160,900,.5),0,-.2,.2,rev=.4); put(146.9,syn_whale(2.6,230),1,0,rev=.7); put(148.0,syn_shimmer(1.4),-11,0,rev=.5); q=E['s_land'][0]; crash(q,3,0,1.3,'stone',3); put(q+.03,smp('spring_05',.75),0,0)
q=E['s_wav'][0]; put(q-1.95,norm(sweepnoise(2.6,K((0,180),(.7,900),(1,2600)),1.3,lambda u:np.where(u<.75,(u/.75)**1.7,np.exp(-(u-.75)*11)))),7,0,at=0,duck=4); splash(q,4,0,.45,3); put(q+.1,norm(bp(ns(1.3),2500,12000)*np.exp(-T(1.3)*3.)),-7,0)
# ---- the quiet part 152.5 - 180.7
bed(152.5,160.,syn_wind(7.5,340,.4,.2),-14,1.,.6); put(154.3,syn_choir(5.4),-9,0,rev=1.); put(154.2,syn_shimmer(3.),-12,0,rev=.9); [put(q,syn_flap(1),-9,p) for q,p in ((155.6,-.3),(157.3,.3))]
slow=lambda x,k:np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
for q,g in ((160.305,3),(161.67,3),(163.55,2),(165.2,2.5),(167.26,3),(168.68,3),(170.7,2)): put(q,syn_boom(1.6,58,27,1.8),g,0,rev=.7,duck=1.5); put(q,syn_whoosh(1.7,70,480,.6),g-3,-.4,.4,at=1.0,rev=.6); put(q,syn_flap(2,.42),g-7,.2,rev=.5); put(q+.02,syn_shimmer(1.4),g-13,0,rev=.8)
put(160.305,slow(smp('bang/bang_03'),.45),0,-.4,rev=.6); put(161.67,slow(smp('bang/bang_03'),.42),0,.4,rev=.6); put(163.6,slow(piano,.55)[:int(2.*SR)],-4,0,rev=.6); put(164.2,slow(syn_roar(1.,60),.45),-3,0,rev=.6); put(166.6,slow(truck(.5),.45),-7,0,rev=.6); put(168.68,slow(syn_jet(2.,.4),.7),-1,0,at=1.1,rev=.4); put(170.,slow(syn_roar(.9,60),.5),0,0,rev=.6)
put(171.7,syn_choir(8.8,(196,261.6,329.6,392,523.3)),-6,0,rev=1.); put(172.0,syn_shimmer(4.),-11,0,rev=.9); put(177.7,syn_shimmer(3.),-10,0,rev=.9); put(178.7,norm(sweepnoise(2.04,K((0,200),(1,3200)),1.,lambda u:u**2.4)),2,0)
# ---- the last chorus 180.7 - 209.7
crash(180.74,5,0,2.2,'stone',4); put(181.35,syn_horn(1.8,.96),0,-.5,-.2,rev=.3); put(182.4,syn_roar(1.7,55),2,.4,rev=.3); put(183.2,syn_theremin(1.2,520,6),-8,-.4,.5); [whoosh(q,-4,-.7*(-1)**i,.7*(-1)**i,d=.6) for i,q in enumerate(beats(180.9,184.3,2))]; [crash(q,-1.5,.5*(-1)**i,.9,m,1) for i,(q,m) in enumerate(zip(beats(181.2,184.3,1),('snow','wood','metal','snow','stone','wood','snow','metal')))]; put(183.6,syn_flap(3,.3),-5,0)
for i,q in enumerate(E['a_hit']): whoosh(q-.02,0,-.5,.4,d=.42,f0=300,f1=1900); put(q,smp('metalwood/wood_hit_04',.75),6,.1,duck=3); put(q,smp('metalwood/wood_breaking_01',.9),2,.1); put(q,syn_boom(.7,130,55),3,.1); put(q+.12,syn_whoosh(.6,1800,500,.2),-3,.2,.9); crash(q+.62,-1,.8,1.,('metal','wood','stone')[i],1)
put(187.35,syn_trumpet(1.4,340),4,-.2,.2,rev=.4,duck=2); [put(187.1+.33*i,smp('metalwood/wood_squeak_02',1.3+.15*i),-9,.3*(-1)**i) for i in range(4)]; whoosh(188.6,-3,.3,-.3,d=.9)
put(189.0,syn_meow(1.5,170),5,.1,rev=.45,duck=2.5); q=E['a_cat'][0]; whoosh(q-.02,2,.4,0,d=.9,f0=110,f1=800); crash(q,5,0,2.2,'snow',4.5); put(191.3,syn_meow(.9,205),1.5,.2,rev=.45)
rumble(192.3,196.1,3.5,85,.6,2.2,0,0); [crash(q,1.5 if i%2==0 else -1,.4*(-1)**i,1.5,'stone' if i%2 else 'wood',2) for i,q in enumerate(beats(192.6,196.,1))]; put(192.5,syn_roar(1.4,40),1,0)
rumble(196.1,197.9,1,90,.5,3.); [put(q,smp('sfx2/sfx100v2_glass_04',.45),-5,.4,inn=True,rev=.05) for q in (196.62,196.80,196.98)]
put(197.89,norm(slow(syn_whoosh(1.2,2200,160,.12),.8)),3,0,rev=.6,duck=3); put(198.,syn_boom(2.4,52,25,1.2),3,0,rev=.6); put(198.0,syn_choir(4.6,(261.6,392,523.3,659.3)),-1,0,rev=1.); put(198.3,syn_shimmer(3.8),-7,0,rev=.9); [put(q,syn_boom(.9,60,32,4.),1,0,rev=.5) for q in beats(199.2,202.2,2)]; put(200.9,norm(sweepnoise(1.55,K((0,250),(1,5200)),1.,lambda u:u**2.6)),4,0)
q=E['a_boom'][0]; crash(q,7,0,3.,'glass',6); put(q,smp('sfx2/sfx100v2_thunder_01',.8,cut=5.),3,0,rev=.4,at=1.0); put(q,smp('scifi/explosion_01',.7),5,0,rev=.4)
for i,(d,n) in enumerate(((.45,1),(.75,3),(1.0,4),(1.25,5),(1.55,6),(1.8,1),(2.05,3),(2.35,5),(2.75,4),(3.3,6),(3.9,1),(4.6,3))): p=(-.7,.5,-.2,.8,-.5,.3)[i%6]; put(q+d-.33,syn_whoosh(.36,900,3400,.7),-7,p); put(q+d,smp(f'bang/fw_0{n}',.8),2.5-.7*max(0,d-1.8),p,rev=.7); put(q+d+.08,norm((g_.random(int(1.0*SR))<.0016)*g_.standard_normal(int(1.0*SR))*np.exp(-T(1.0)*2.2)+1e-6*ns(1.0)),-4-.8*d,p)
put(205.2,syn_flap(3,.36),-3,0); put(206.35,syn_boom(.8,85,42),2,0); put(206.37,syn_crunch(.4),-4,0); put(206.9,smp('creature/breath',.6),-5,0)
# ---- the church 209.7 - 241.7
bell=syn_clang(196,5.5)+.5*syn_clang(392,5.5); bell=norm(bell); bed(209.6,242.5,syn_wind(32.9,300,.45,.16),-13,1.5,2.)
[put(q,bell,g,-.4,rev=1.) for q,g in ((210.4,-4),(212.2,-6),(214.0,-8),(238.3,-4),(240.1,-5),(241.9,-6))]
put(211.0,norm(bp(ns(4.0),500,3800))*np.interp(T(4.),(0,1.5,3.6,3.9,4.),(0,.6,1,.3,0)),-8,.6,0); put(214.72,syn_crunch(.6),-3,0); put(214.9,smp('spring_05',.7),-11,0)
put(214.98,smp('metalwood/wood_squeak_01',.32),-2,0); put(215.50,smp('metalwood/wood_squeak_02',.30),-4,0); put(216.08,syn_boom(.7,85,45),3,0); [put(216.08+.05*i,syn_crunch(.45),0-2*i,.1*i) for i in range(4)]; put(216.6,syn_shimmer(1.2),-15,.1,rev=.5)
put(221.75,smp('creature/breath',.55),-4,0); put(227.95,syn_boom(.9,70,36),1,0); put(228.9,syn_crunch(.3),-6,0)
put(230.35,syn_boom(2.2,70,26,1.6),6,0,rev=.6); put(230.36,syn_clang(65,3.),-2,0,rev=.7); put(230.9,slow(syn_roar(.9,50),.8),-1,.4,rev=.5); put(231.75,syn_theremin(1.5,300,5),-9,-.6,rev=.5); put(232.15,syn_meow(.8,150),-1,.1,rev=.5); put(232.75,truck(.18,1.6),-5,-.1,rev=.5); put(232.98,truck(.3,1.6),-4,-.1,rev=.5)
put(233.7,smp('creature/breath',.42),0,0); put(233.75,norm(sweepnoise(1.3,K((0,900),(1,420)),.8,lambda u:np.clip(u/.1,0,1)*(1-u)**1.5)),-4,0); put(236.4,syn_shimmer(1.6),-10,0,rev=.7)
put(238.05,syn_flap(2,.5),-3,.1); put(238.1,syn_choir(4.6),-5,0,rev=1.); put(238.4,syn_shimmer(3.4),-9,0,rev=.9); [put(238.6+.62*i,syn_crunch(.25),-9-i,.1) for i in range(4)]
# ---- Happy New Year (244.51 s, a firework on every beat): far away, soft, under the last notes of the song. The church bells ring the new year in
for i,p in enumerate((-.4,.6,-.2,.5,.7,-.7,.6,-.7,.7,-.5,.6)):
    q=244.51+.4526*i; g=(0,0,0,0,1,3,8,9,9,8,7)[i]; put(q-.74,syn_whoosh(.74,700,2600,.75),-17+g,p*.8,p,rev=.6); put(q,smp(f'bang/fw_0{1+i%6}',.72+.05*(i%3),hi=5200),(-3.5 if i==0 else -8.-(i%2))+g,p,rev=.9); put(q+.02,syn_boom(.8,75,38),(-7 if i==0 else -13)+g,p*.6,rev=.7)
    if i in (0,3,7,10): put(q+.35,norm(np.convolve((np.random.default_rng(50+i).random(int(1.5*SR))>.9992)*np.random.default_rng(80+i).normal(size=int(1.5*SR)),bp(ns(.012),2500,9000)*np.exp(-T(.012)*300),'same')*np.exp(-T(1.5)*1.5)),-19+g,p,rev=.7)
[put(q,bell,g,-.4,rev=1.) for q,g in ((243.7,-7),(245.5,-8),(247.3,-10))]; put(244.51,syn_shimmer(3.),-12,0,rev=.9)
