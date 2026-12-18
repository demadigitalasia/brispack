import bpy,sys,os,numpy as np
from mathutils import Vector
pose=sys.argv[sys.argv.index('--')+1]; out=sys.argv[sys.argv.index('--')+2]
sc=bpy.context.scene
sc.frame_set(1 if pose=='closed' else 150)
for o in bpy.data.objects:
    if o.animation_data: o.animation_data_clear()
base=bpy.data.objects['Base']; base.rotation_euler=(0,0,0)
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
IM=bpy.data.images
def mat_simple(name,col,rough):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=col; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=0; return m
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    return tuple((x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4) for x in c)+(1,)
def mat_tex(name,img,uvname,rough,alpha=False):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    uv=nt.nodes.new('ShaderNodeUVMap'); uv.uv_map=uvname
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=img; t.extension='CLIP' if alpha else 'REPEAT'
    nt.links.new(uv.outputs['UV'],t.inputs['Vector']); nt.links.new(t.outputs['Color'],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=0
    if alpha:
        nt.links.new(t.outputs['Alpha'],b.inputs['Alpha']); m.surface_render_method='BLENDED' if hasattr(m,'surface_render_method') else None
    return m
M_in=mat_tex('GLB_Inside',IM['inside-pattern.png'],'Print80',0.7)
M_kr=mat_simple('GLB_Kraft',lin('#B98A5A'),0.85)
M_ed=mat_simple('GLB_KraftEdge',lin('#8E6A45'),0.9)
M_dl=mat_tex('GLB_Decal_Lid',IM['lid-logo-navy.png'],'GLBDecal',0.75,True)
M_df=mat_tex('GLB_Decal_Front',IM['front-mark-navy.png'],'GLBDecal',0.75,True)
mp={'Inside_Print':M_in,'Kraft_Outer':M_kr,'Kraft_Edge':M_ed}
meshobjs=[o for o in bpy.data.objects if o.type=='MESH' and o.users_collection and o.users_collection[0].name in('Box','Fold_Bridges')]
decals=[]
for n,mapname,mat in (('Lid','Lid150',M_dl),('Wall_Front','Front28',M_df),('Lid_Front','Front28',M_df)):
    o=bpy.data.objects[n]; oe=o.evaluated_get(dg); me=oe.to_mesh()
    uvl=me.uv_layers[mapname].data
    best=None
    for p in me.polygons:
        if p.material_index==1 and (best is None or p.area>best.area): best=p
    P=[];U=[]
    for l in best.loop_indices:
        P.append(list(me.vertices[me.loops[l].vertex_index].co)+[1]); U.append([uvl[l].uv.x,uvl[l].uv.y,1])
    P=np.array(P);U=np.array(U)
    Msol,res,_,_=np.linalg.lstsq(U,P[:,:3],rcond=None)   # P = U @ Msol
    nrm=best.normal.copy()
    corners=[Vector(np.array([u,v,1])@Msol)+nrm*0.06 for u,v in((0,0),(1,0),(1,1),(0,1))]
    print("DECAL",n,mapname,"size mm",round((corners[1]-corners[0]).length,1),round((corners[3]-corners[0]).length,1),"normal",tuple(round(x,2) for x in nrm),"fit res",float(np.max(res)) if len(res) else 0)
    oe.to_mesh_clear()
    dm=bpy.data.meshes.new('Decal_'+n); dm.from_pydata([tuple(c) for c in corners],[],[(0,1,2,3)])
    uvn=dm.uv_layers.new(name='GLBDecal')
    for l,(u,v) in zip(dm.polygons[0].loop_indices,((0,0),(1,0),(1,1),(0,1))): uvn.data[l].uv=(u,v)
    do=bpy.data.objects.new('Decal_'+n,dm); sc.collection.objects.link(do); do.parent=o; do.data.materials.append(mat); decals.append(do)
for o in meshobjs:
    for s in o.material_slots:
        if s.material and s.material.name in mp: s.material=mp[s.material.name]
root=bpy.data.objects.new('Box_root_m',None); sc.collection.objects.link(root); root.scale=(0.001,0.001,0.001)
base.parent=root
bpy.ops.object.select_all(action='DESELECT')
for o in meshobjs+decals+[root]: o.select_set(True)
bpy.context.view_layer.objects.active=base
bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',use_selection=True,export_apply=True,export_yup=True,export_cameras=False,export_lights=False,export_animations=False,export_image_format='AUTO')
print("EXPORTED",out,os.path.getsize(out))
