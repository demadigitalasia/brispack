import bpy, math, json, sys
import numpy as np
from mathutils import Vector, Euler

sc=bpy.context.scene
F0,F1=1,150
AX={'X':0,'Y':1,'Z':2}
panels=[o for o in bpy.data.objects if 'fold_axis' in o.keys()]
P={o.name:o for o in panels}
base=P.get('Base') or bpy.data.objects['Base']

def fcs(obj):
    act=obj.animation_data.action if obj.animation_data else None
    if not act: return []
    if hasattr(act,'fcurves'): return list(act.fcurves)
    out=[]
    for l in act.layers:
        for st in l.strips:
            for cb in st.channelbags: out+=list(cb.fcurves)
    return out
def ease(t):
    t=max(0.0,min(1.0,t)); return t*t*t*(t*(6*t-15)+10)   # smootherstep, soft in/out
def seg(f,f0,f1):
    return ease((f-f0)/float(f1-f0))

# clear old animation
for o in bpy.data.objects:
    if o.animation_data: o.animation_data_clear()

closed={n:float(o['closed_deg']) for n,o in P.items()}

def angles(f):
    a={}
    for n,c in closed.items(): a[n]=c
    # 50-62: lid front swings out to free the tuck pocket
    a['Lid_Front']=90+(72-90)*seg(f,50,60)
    # 62-90: lid opens to 110 deg (rel 90 -> -20)
    lid=90+(-20-90)*seg(f,62,90)
    # 98-108: lid goes flat behind (rel -90), lid front / dust flatten
    lid=lid+(-90-(-20))*seg(f,98,108) if f>=98 else lid
    a['Lid_Front']=a['Lid_Front']+(0-72)*seg(f,98,108)
    a['Lid_Tuck']=180+(0-180)*seg(f,102,110)
    for n in ('Dust_L','Dust_R'):
        a[n]=closed[n]*(1-seg(f,98,108))
    # walls
    a['Wall_Back']=90*(1-seg(f,106,118))
    a['Wall_Front']=-90*(1-seg(f,108,120))
    a['Wall_L']=90*(1-seg(f,126,138))
    a['Wall_R']=-90*(1-seg(f,129,141))
    for i,n in enumerate(('Ear_L1','Ear_L2','Ear_R1','Ear_R2')):
        a[n]=closed[n]*(1-seg(f,116+i,126+i))
    a['Wall_L_In']=180*(1-seg(f,120,130))
    a['Wall_R_In']=-180*(1-seg(f,121,131))
    # lid stays horizontal while the back wall lowers
    if f>=106: lid=-a['Wall_Back']
    a['Lid']=lid
    return a

def base_z(f):
    return math.radians(45*seg(f,1,50))

for o in panels: o.rotation_mode='XYZ'
def apply_pose(f):
    a=angles(f)
    for n,o in P.items():
        idx=AX[o['fold_axis']]
        r=list(o.rotation_euler); r[idx]=math.radians(a[n]); o.rotation_euler=Euler(r,'XYZ')
    base.rotation_euler=Euler((0,0,base_z(f)),'XYZ')

def key_pose(f):
    for n,o in P.items():
        o.keyframe_insert('rotation_euler',index=AX[o['fold_axis']],frame=f)
    base.keyframe_insert('rotation_euler',index=2,frame=f)

for f in range(F0,F1+1):
    apply_pose(f); key_pose(f)
# linear between per-frame keys (curves already eased in python)
for o in list(P.values())+[base]:
    for fc in fcs(o):
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'

# ---------- camera fit ----------
cam=sc.camera; cd=cam.data
tan_h=(cd.sensor_width/2)/cd.lens
az=math.radians(-45)
def elev(f): return 30+8*ease((f-1)/99.0)+24*ease((f-100)/50.0)
box_objs=[o for o in bpy.data.objects if o.type=='MESH' and any(c.name in('Box','Fold_Bridges') for c in o.users_collection)]
def points(f):
    sc.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); pts=[]
    for o in box_objs:
        oe=o.evaluated_get(dg); me=oe.to_mesh(); mw=np.array(oe.matrix_world)
        v=np.array([x.co[:] for x in me.vertices]); oe.to_mesh_clear()
        if len(v): pts.append((v@mw[:3,:3].T)+mw[:3,3])
    return np.vstack(pts)
def basis(e):
    d=np.array([math.cos(e)*math.cos(az),math.cos(e)*math.sin(az),math.sin(e)])
    fwd=-d; right=np.cross(fwd,[0,0,1]); right/=np.linalg.norm(right); up=np.cross(right,fwd)
    return d,fwd,right,up
def ndc(p,T,dist,e):
    d,fwd,right,up=basis(e); C=T+d*dist; v=p-C; zc=v@fwd
    return (v@right)/zc/tan_h,(v@up)/zc/tan_h
TARGET=0.76
Ts=[];Ds=[];frames=list(range(F0,F1+1))
for f in frames:
    p=points(f); e=math.radians(elev(f)); d,fwd,right,up=basis(e)
    T=(p.min(0)+p.max(0))/2; dist=1000.0
    for _ in range(60):
        x,y=ndc(p,T,dist,e)
        mx,my=(x.max()+x.min())/2,(y.max()+y.min())/2
        ext=max((x.max()-x.min())/2,(y.max()-y.min())/2)
        T=T+right*mx*dist*tan_h*0.8+up*my*dist*tan_h*0.8
        dist*=(ext/TARGET)**0.8
    Ts.append(T);Ds.append(dist)
Ts=np.array(Ts);Ds=np.array(Ds)
def smooth(a,sig):
    r=int(sig*3);k=np.exp(-0.5*(np.arange(-r,r+1)/sig)**2);k/=k.sum()
    pad=np.concatenate([np.repeat(a[:1],r,0),a,np.repeat(a[-1:],r,0)])
    return np.stack([np.convolve(pad[:,i],k,'valid') for i in range(a.shape[1])],1) if a.ndim==2 else np.convolve(pad,k,'valid')
# envelope so the smoothed distance never shrinks below what a frame needs
env=np.array([Ds[max(0,i-14):i+15].max() for i in range(len(Ds))])
Dsm=smooth(env,6); Tsm=smooth(Ts,6)
cam.animation_data_clear()
report=[]
for i,f in enumerate(frames):
    e=math.radians(elev(f)); d,fwd,right,up=basis(e)
    C=Tsm[i]+d*Dsm[i]
    cam.location=Vector(C)
    q=Vector(-d).to_track_quat('-Z','Y'); cam.rotation_euler=q.to_euler('XYZ', cam.rotation_euler)
    cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_euler',frame=f)
    p=points(f); x,y=ndc(p,Tsm[i],Dsm[i],e)
    report.append((f,float(x.min()),float(x.max()),float(y.min()),float(y.max())))
for fc in fcs(cam):
    for kp in fc.keyframe_points: kp.interpolation='LINEAR'
mx=max(max(abs(r[1]),abs(r[2]),abs(r[3]),abs(r[4])) for r in report)
mg=(1-mx)/2*100
print("MAXNDC",round(mx,3),"MIN_MARGIN_PERCENT_OF_FRAME",round(mg,2))
json.dump(report,open('/private/tmp/claude-501/s/043234617389/scratchpad/b7/margins.json','w'))
sc.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index('--')+1])
print("SAVED")
