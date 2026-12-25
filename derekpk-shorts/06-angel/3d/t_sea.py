from sea import *
def build():
    global B,W,D,car,man,SH
    reset('fire_sky',1.0,rad(0),((.97,.24,.10),4.5,(1,.42,.16),1.)); W=Sea(); B=Bridge(-900,2400); D=Drops(); car=Car(); man=Driver(); SH=Shark()
    for n in range(-12,-1): B.fall[n]=100-1.8+.35*(n+9)
    for n,T in B.hits(): D.go(T,(n*12+6,0,LEVEL),n=900,line=(12,11,0),seed=n)
def pose(t,c,ft):
    B.pose(t); car.set(t,((t-100)*22,-1.9,0),dist=t*22); man.sit(ft,car,f=singer(ft)); SH.set(t,((t-100)*22-8,0,8.5),rz(1.0)@ry(-.2),jaw=1,bend=-.2)
CUTS=[Shot(100,100.1,lambda t,f:dict(p=(-46,-48,24),to=(20,0,2),lens=24,f=8,focus=60)),Shot(100.1,100.2,lambda t,f:dict(p=(13,2.6,1.2),to=(-4,0,3),lens=24,f=8,focus=10)),Shot(100.2,100.3,lambda t,f:dict(p=(-12,1.5,3),to=(20,0,4),lens=20,f=8,focus=14)),Shot(100.3,100.4,lambda t,f:dict(p=(-20,-60,-6),to=(-10,0,2),lens=28,f=8,focus=60))]
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=.2,look='AgX - Medium High Contrast'))
