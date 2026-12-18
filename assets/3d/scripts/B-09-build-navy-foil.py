import bpy,sys
sc=bpy.context.scene
src=bpy.data.materials['Kraft_Outer']; m=src.copy(); m.name='Navy_Foil_Board'; nt=m.node_tree; N=nt.nodes; L=nt.links
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    return tuple((x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4) for x in c)+(1,)
navy=lin('#1C2161'); navy2=lin('#20266C'); foil=lin('#C9CDD3')
N['Kraft +/- 3%'].inputs['Color1'].default_value=navy; N['Kraft +/- 3%'].inputs['Color2'].default_value=navy2
N['Paper relief'].inputs['Strength'].default_value=0.02
bsdf=N['Paper BSDF']
# foil only on the lid logo
lid=N['lid-logo-navy']; front=N['front-mark-navy']
for l in list(nt.links):
    if l.to_node.name=='Flexo alpha': nt.links.remove(l)
L.new(lid.outputs['Alpha'],N['Flexo alpha'].inputs[0]); N['Flexo alpha'].operation='MAXIMUM'
N['Flexo alpha'].inputs[1].default_value=0.0
N['Navy flexo'].inputs['Color2'].default_value=foil
# roughness: board 0.6 -> foil 0.22
ir=N['Ink roughness']; ir.operation='MULTIPLY_ADD'; ir.inputs[1].default_value=-0.38; ir.inputs[2].default_value=0.60
# metallic = foil alpha
L.new(N['Flexo alpha'].outputs[0],bsdf.inputs['Metallic'])
# deboss: lid foil 0.15 mm, front blind deboss 0.3 mm via second bump
mx=N.new('ShaderNodeMath'); mx.operation='MAXIMUM'; mx.name='Deboss height'
half=N.new('ShaderNodeMath'); half.operation='MULTIPLY'; half.inputs[1].default_value=0.5
L.new(lid.outputs['Alpha'],half.inputs[0]); L.new(half.outputs[0],mx.inputs[0]); L.new(front.outputs['Alpha'],mx.inputs[1])
inv=N.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1.0; L.new(mx.outputs[0],inv.inputs[1])
bp=N.new('ShaderNodeBump'); bp.name='Deboss bump'; bp.inputs['Strength'].default_value=1.0; bp.inputs['Distance'].default_value=0.3
L.new(inv.outputs[0],bp.inputs['Height']); L.new(N['Paper relief'].outputs['Normal'],bp.inputs['Normal'])
L.new(bp.outputs['Normal'],bsdf.inputs['Normal'])
bsdf.inputs['Metallic'].default_value=0.0
bsdf.inputs['Specular IOR Level'].default_value=0.25
dk=N.new('ShaderNodeMixRGB'); dk.blend_type='MIX'; dk.inputs['Color2'].default_value=lin('#0F1240')
fa=N.new('ShaderNodeMath'); fa.operation='MULTIPLY'; fa.inputs[1].default_value=0.7
L.new(front.outputs['Alpha'],fa.inputs[0]); L.new(fa.outputs[0],dk.inputs['Fac'])
L.new(N['Kraft +/- 3%'].outputs['Color'],dk.inputs['Color1']); L.new(dk.outputs['Color'],N['Navy flexo'].inputs['Color1'])
bp.inputs['Strength'].default_value=3.0
for o in bpy.data.objects:
    if o.type=='MESH':
        for s in o.material_slots:
            if s.material==src: s.material=m
w=bpy.data.worlds.new('Foil_Studio'); w.use_nodes=True; sc.world=w
wn=w.node_tree.nodes; wl=w.node_tree.links
for n in list(wn): wn.remove(n)
tc=wn.new('ShaderNodeTexCoord'); sep=wn.new('ShaderNodeSeparateXYZ'); ramp=wn.new('ShaderNodeValToRGB'); bg=wn.new('ShaderNodeBackground'); out=wn.new('ShaderNodeOutputWorld')
wl.new(tc.outputs['Generated'],sep.inputs[0]); wl.new(sep.outputs['Z'],ramp.inputs[0])
ramp.color_ramp.elements[0].position=0.45; ramp.color_ramp.elements[0].color=(0.02,0.025,0.05,1)
ramp.color_ramp.elements[1].position=0.68; ramp.color_ramp.elements[1].color=(1,1,1,1)
bg.inputs['Strength'].default_value=0.0
wl.new(ramp.outputs['Color'],bg.inputs['Color']); wl.new(bg.outputs['Background'],out.inputs['Surface'])
sc.render.film_transparent=True
# reflector card: seen only by glossy rays (foil), invisible to camera and diffuse light
import math
from mathutils import Vector
bpy.ops.mesh.primitive_plane_add(size=1,location=(-470,470,380)); card=bpy.context.object; card.name='Foil_Reflector'
card.scale=(1400,1000,1); card.rotation_euler=(Vector(card.location*-1)).to_track_quat('Z','Y').to_euler()
mat=bpy.data.materials.new('Foil_Reflector_Mat'); mat.use_nodes=True; mn=mat.node_tree.nodes; ml=mat.node_tree.links
for n in list(mn): mn.remove(n)
em=mn.new('ShaderNodeEmission'); em.inputs['Strength'].default_value=3.0; em.inputs['Color'].default_value=(1,1,1,1)
mo=mn.new('ShaderNodeOutputMaterial'); ml.new(em.outputs[0],mo.inputs['Surface']); card.data.materials.append(mat)
card.visible_camera=False; card.visible_diffuse=False; card.visible_shadow=False; card.visible_transmission=False; card.visible_volume_scatter=False
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
cp=bpy.context.preferences.addons['cycles'].preferences
cp.compute_device_type='METAL'; cp.get_devices()
for d in cp.devices: d.use=True
sc.cycles.device='GPU'
out='/private/tmp/claude-501/s/043234617389/scratchpad/b7/stills/'
sc.render.resolution_x=sc.render.resolution_y=1000; sc.cycles.samples=96
sc.frame_set(25); sc.render.filepath=out+'navy-test-25.png'; bpy.ops.render.render(write_still=True)
sc.frame_set(50); sc.render.filepath=out+'navy-test-50.png'; bpy.ops.render.render(write_still=True)
sc.render.resolution_x=sc.render.resolution_y=2400; sc.cycles.samples=192
sc.frame_set(25); sc.render.filepath=out+'hero-navy-foil.png'; bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index('--')+1])
print("NAVYOK")
