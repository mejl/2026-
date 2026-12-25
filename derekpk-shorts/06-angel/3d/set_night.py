# the quiet part. Film 152.5 - 159.7 (we see the angel for the first time) and 171.7 - 180.74 (he shines). The memories in between are shots in the other sets
from night import *
SP=17.; X=lambda t:(t-152.5)*SP
def build():
    global car,man,a,gl,sh,key_
    env(-60,X(181)+260); car=Car(); beams(car); [setattr(l,'energy',l.energy*.20) for l in car.L]; man=Driver(); a=Angel(1.); gl=Glow(); sh=shine(a); l=bpy.data.lights.new('key','AREA'); l.size=.8; l.color=(.86,.92,1.); key_=link(bpy.data.objects.new('key',l)); key_.visible_camera=key_.visible_glossy=False
def pose(t,c,ft):
    x=X(t); y=LANE+.12*nz(t,3,.3); car.set(t,(x,y,0),yaw=.012*nz(t,4,.4),dist=x,steer=.03*nz(t,5,.5),hand=.08*math.sin(t*1.3)+.05*nz(t,6,.9),bounce=.8,swing=.1*math.sin(t*2)); g=e(t,173.2,177.); up=e(t,152.9,153.8)*(1-e(t,155.6,156.6))+e(t,175.3,176.2)
    car.cy=c.k.get('cy',0.)
    f=singer(ft,look=(0,.55*up),smile=.45+.4*g,brow=.35*up); man.sit(ft,car,turn=.10*math.sin(t*.7),nod=-.42*up,beat=0,groove=.45,tap=.3,f=f); show(car.o['B_glass'],not c.k.get('inside'))
    if t<170:
        w=e(t,157.2,157.7)*(1-e(t,158.6,159.1)); u=.35*e(t,156.9,157.6); cling(a,t,car,wind=.8,look=.7*e(t,156.2,156.8)*(1-e(t,157.4,157.9))-.6*e(t,158.6,159.0),up=u,one=w,f=face(t,smile=0.,worry=.75,talk=.30+.28*math.sin(t*2*pi*.95),seed=3,eyes=.62+.3*e(t,156.3,156.8),look=(0,.1),wide=.3*e(t,158.7,159.1))); gl.set(car.at((-.1,0,1.9)),16.,6.); k_=e(t,154.6,156.6); place(key_,car.at((1.9,.9,2.9)),(V((-1.9,-.8,-1.0))).to_track_quat('-Z','Y')); key_.data.energy=9+34*k_; key_.data.keyframe_insert('energy',frame=F[0]); sh(.02)
    else:
        kp=car.at((1.9,-2.0,2.9)); place(key_,kp,(car.at((-.4,0,2.1))-kp).to_track_quat('-Z','Y')); key_.data.color=(1,.80,.52); key_.data.energy=20+190*g; key_.data.keyframe_insert('energy',frame=F[0]); k=e(t,171.9,174.2); b=.5+.5*math.sin(t*1.7)
        if k<.5: cling(a,t,car,wind=.7,up=.25+1.1*k,f=face(t,smile=.1,worry=.5*(1-k),talk=.15,seed=3,eyes=.6))
        else: kneel(a,t,car,spread_=.55+1.0*e(t,173.6,176.5),f=face(t,smile=.55,eyes=.10+.0*b,seed=3))
        gl.set(car.at((-.5,0,1.7)),40.+(560.+60*b)*g,5+(1900+160*b)*g); sh(.01+.75*g+.12*g*b)
    for l in car.L: l['b']=l.get('b',l.energy); l.energy=l['b']*(1+2.0*g); l.color=(1,.74,.42) if t>170 else (1,.86,.70); l.keyframe_insert('energy',frame=F[0]); l.keyframe_insert('color',frame=F[0])
CUTS=[
 Shot(152.50,159.68,lambda t,f:dict(p=car.at(keys(t,(152.5,(1.72,.40,1.20)),(154.9,(1.95,.42,1.24)),(156.5,(2.35,.70,2.28)),(159.68,(2.05,1.0,2.12)))),to=car.at(keys(t,(152.5,(.0,.36,1.165)),(154.9,(.0,.36,1.18)),(156.5,(-.2,.08,1.78)),(159.68,(-.2,.0,1.90)))),lens=keys(t,(152.5,92.),(154.5,84.),(156.4,34.),(159.6,40.)),f=4.,focus=keys(t,(152.5,1.72),(154.9,1.95),(156.4,2.3),(159.6,2.1)),hand=.3)),
 Shot(171.72,174.90,lambda t,f:dict(p=car.at(keys(t,(171.72,(3.7,-3.1,1.55)),(174.9,(3.3,-3.6,1.95)))),to=car.at(keys(t,(171.72,(-.3,0,1.60)),(174.9,(-.5,0,1.95)))),lens=33,f=4,focus=4.8,hand=.3)),
 Shot(174.90,177.60,lambda t,f:dict(p=car.at(keys(t,(174.9,(.62,-.17,1.24)),(177.6,(.53,-.12,1.25)))),to=car.at((-.35,.35,1.19)),lens=30,f=5,focus=.9,hand=.25),front=1,inside=1,cy=.05),
 Shot(177.60,180.74,lambda t,f:dict(p=V((X(t),LANE,0))+keys(t,(177.6,(-9.,5.,4.2)),(180.74,(-26.,13.,19.))),to=V((X(t),LANE,0))+keys(t,(177.6,(.5,0,1.7)),(180.74,(6,0,1.))),lens=27,f=5.6,focus=keys(t,(177.6,11.),(180.7,33.)),hand=.3)),
]
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=.9,look='AgX - Medium High Contrast'))
