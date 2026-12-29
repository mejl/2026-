# the quiet part. Film 152.5 - 159.7 (we see the angel for the first time) and 171.7 - 180.74 (he shines). The memories in between are shots in the other sets
from night import *
import film
SP=17.; X=lambda t:(t-152.5)*SP
HL=[]
def build():
    global car,man,a,gl,sh,key_
    env(-60,X(181)+260); GLASS[0]=(.10,.12,.125); car=Car(); HL[:]=beams(car); [setattr(l,'energy',l.energy*.20) for l in car.L]; man=Driver(); a=Angel(.6); gl=Glow(); sh=shine(a); l=bpy.data.lights.new('key','AREA'); l.size=.8; l.color=(.86,.92,1.); key_=link(bpy.data.objects.new('key',l)); key_.visible_camera=key_.visible_glossy=False
    film.HOOKS.append(lambda t,c,C,cam:[setattr(o,'visible_glossy',t>165) for o in [a.halo]+list(a.halo.children_recursive)])        # the halo mirrored in the windscreen looked like a yellow cord hanging in the car
def pose(t,c,ft):
    for o_,l_ in gl.l: l_.color=(1,.95,.88) if t<170 else (1,.70,.34); l_.keyframe_insert('color',frame=F[0])          # white light under the wings when we see him for the first time (golden light made them look like brown leather)
    for l in HL: l.energy=9000. if t>177.58 else 2600.; l.keyframe_insert('energy',frame=F[0])          # from the air you see how the lamps light the snow in front of him
    x=X(t); y=LANE+.12*nz(t,3,.3); car.cy=c.k.get('cy',0.); car.set(t,(x,y,0),yaw=.012*nz(t,4,.4),dist=x,steer=.03*nz(t,5,.5),hand=.08*math.sin(t*1.3)+.05*nz(t,6,.9),bounce=.8,swing=.1*math.sin(t*2)); g=e(t,173.2,177.); up=e(t,152.9,153.8)*(1-e(t,155.6,156.6))+e(t,175.3,176.2)
    f=singer(ft,look=(0,.55*up),smile=.45+.4*g,brow=.35*up); man.sit(ft,car,turn=.10*math.sin(t*.7),nod=-.42*up,beat=0,groove=.45,tap=.3,f=f); show(car.o['B_glass'],not c.k.get('inside'))
    if t<170:
        w=e(t,157.2,157.7)*(1-e(t,158.6,159.1)); u=.35*e(t,156.9,157.6); cling(a,t,car,wind=.8,look=.7*e(t,156.2,156.8)*(1-e(t,157.4,157.9))-.6*e(t,158.6,159.0),up=u,one=w,lie=1.,wing=(lp(-.36,-.55,e(t,154.6,156.4))+.10*math.sin(t*8.1),lp(.34,.24,e(t,154.6,156.4))+.11*math.sin(t*6.7),.32+.16*math.sin(t*6.7-.6)),f=face(t,smile=0.,worry=.75,talk=.30+.28*math.sin(t*2*pi*.95),seed=3,eyes=.62+.3*e(t,156.3,156.8),look=(0,.1),wide=.3*e(t,158.7,159.1))); gl.set(car.at((-.1,0,1.9)),20.,8.); k_=e(t,154.6,156.6); kp=car.at((lp(1.9,2.2,k_),lp(.5,1.35,k_),lp(2.9,2.45,k_))); place(key_,kp,(car.at((-.05,0,lp(1.8,2.05,k_)))-kp).to_track_quat('-Z','Y')); key_.data.energy=26+28*k_; key_.data.keyframe_insert('energy',frame=F[0]); sh(.13,(.84,.92,1.))
    else:
        kp=car.at((1.9,-2.0,2.9)); place(key_,kp,(car.at((-.4,0,2.1))-kp).to_track_quat('-Z','Y')); key_.data.color=(lp(.93,1,g),lp(.92,.80,g),lp(.92,.52,g)); key_.data.keyframe_insert('color',frame=F[0]); key_.data.energy=62+148*g; key_.data.keyframe_insert('energy',frame=F[0]); k=sm((t-171.95)/1.45); b=.5+.5*math.sin(t*1.7)
        up_=e(t,174.2,175.2); blend(a,t,lambda q:cling(q,t,car,wind=.6,up=.35,lie=1.,kick=1-e(t,171.75,172.25),wing=(-.30+.08*math.sin(t*8.1),-.42+.1*math.sin(t*6.7),.34+.12*math.sin(t*6.7-.6)),f=face(t,smile=.1,worry=.5,talk=.15,seed=3,eyes=.6)),lambda q:kneel(q,t,car,spread_=.45+1.1*e(t,173.2,176.5),head=.16-.62*up_,f=face(t,smile=.35+.35*up_,eyes=.05+.75*up_,worry=.35*(1-up_),talk=.10+.12*max(0,math.sin(t*5.2))*(1-up_),seed=3)),k,arc=.10)
        gl.set(car.at((-.5,0,1.7)),40.+(560.+60*b)*g,5+(1900+160*b)*g); sh(.01+.75*g+.12*g*b)
    for l in car.L: l['b']=l.get('b',l.energy); l.energy=l['b']*(1+2.0*g+(.8 if t<165 else 0)); l.color=(1,.74,.42) if t>170 else (1,.86,.70); l.keyframe_insert('energy',frame=F[0]); l.keyframe_insert('color',frame=F[0])
NP=lambda t:keys(t,(152.5,(1.72,.40,1.20)),(154.9,(1.95,.42,1.24)),(156.5,(3.30,1.00,1.84)),(159.68,(3.00,.66,1.72)))
CUTS=[
 # his singing face through the windscreen; the camera rises, and on the roof lies somebody (both in one picture: from above the edge of the roof cut off his head)
 Shot(152.50,159.68,lambda t,f:dict(p=car.at(NP(t)),to=car.at(keys(t,(152.5,(.0,.36,1.165)),(154.9,(.0,.36,1.18)),(156.5,(-.20,.12,1.56)),(159.68,(-.28,.08,1.57)))),lens=keys(t,(152.5,92.),(154.5,84.),(156.4,47.),(159.6,58.)),f=keys(t,(152.5,4.),(156.4,7.),(158.2,9.)),focus=lp(keys(t,(152.5,1.72),(154.9,1.95),(156.4,3.3)),(a.root.location+a.root.rotation_quaternion@(a.H['Bip01 Head']+a.D['Bip01 Head']@V((.09,0,.07)))-car.at(NP(t))).length,e(t,154.9,155.5)),hand=.3),halo=1),
 Shot(171.72,174.90,lambda t,f:dict(p=car.at(keys(t,(171.72,(3.0,-2.3,1.60)),(174.9,(1.95,-1.75,2.12)))),to=car.at(keys(t,(171.72,(-.2,0,1.55)),(174.9,(-.45,.02,2.10)))),lens=keys(t,(171.72,34.),(174.9,42.)),f=4,focus=keys(t,(171.72,3.7),(174.9,2.95)),hand=.3),halo=1),
 Shot(174.90,177.60,lambda t,f:dict(p=car.at(keys(t,(174.9,(.60,.10,1.215)),(177.6,(.48,.13,1.215)))),to=car.at((-.2,.36,1.185)),lens=41,f=4,focus=keys(t,(174.9,.78),(177.6,.68)),hand=.25),front=1,inside=1,cy=-.10),
 Shot(177.60,180.74,lambda t,f:dict(p=V((X(t),LANE,0))+keys(t,(177.6,(-9.,5.,4.2)),(180.74,(-26.,13.,19.))),to=V((X(t),LANE,0))+keys(t,(177.6,(.5,0,1.7)),(180.74,(6,0,1.))),lens=27,f=5.6,focus=keys(t,(177.6,11.),(180.7,33.)),hand=.3)),
]
if __name__=='__main__': main(build,pose,CUTS,dict(exposure=.9,look='AgX - Medium High Contrast'))
