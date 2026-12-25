# pick.py <set> <shot> <frame> x,y x,y ... (0..1 from the top left): which object is at that place of the picture? Also makes the picture in full quality in t/pick
import sys,importlib; sys.path.insert(0,'/home/user/2026-/derekpk-shorts/06-angel/3d'); name,shot,frame=sys.argv[1:4]; pts=[tuple(map(float,q.split(','))) for q in sys.argv[4:]]
open('t/pick.txt','w').write(frame); sys.argv=['x','t/pick',shot,'@t/pick.txt','1280','720','6']; import film,os; from film import *; M=importlib.import_module(name); os.makedirs('t/pick',exist_ok=True)
R0=film.render_one
def ro(p,f,w,h,s,**k):
    sc=bpy.context.scene; sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); c=sc.camera; m=c.matrix_world; fr=c.data.view_frame(scene=sc); print('built camera',[round(v,2) for v in m.translation],'lens',c.data.lens)
    for x,y in pts:
        tr,br,bl,tl=fr; q=tl+(tr-tl)*x+(bl-tl)*y; d=(m.to_3x3()@q).normalized(); o=m.translation.copy()
        for i in range(8):
            ok,loc,n,ix,ob,_=sc.ray_cast(dg,o,d)
            if not ok: print('built  ',x,y,'nothing more'); break
            print('built  ',x,y,'hit',ob.name,ob.data.name,'mat',[s.material.name for s in ob.material_slots if s.material][:2],'dist %.2f'%(loc-m.translation).length,'scale',round(ob.matrix_world.to_scale()[0],3)); o=loc+d*.01
    R0(p,f,w,h,s,**k)
film.render_one=ro
film.main(M.build,M.pose,M.CUTS,dict(exposure=.15) if not hasattr(M,'LOOK') else M.LOOK,getattr(M,'TIME',None))
