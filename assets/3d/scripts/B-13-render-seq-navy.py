# Render urutan 150 frame varian navy foil dari box-mailer-navy.blend.
# Pakai: Blender -b box-mailer-navy.blend --python scripts/B-13-render-seq-navy.py [-- test DIR f1,f2,...]
import bpy,sys
sc=bpy.context.scene
cp=bpy.context.preferences.addons['cycles'].preferences
cp.compute_device_type='METAL'; cp.get_devices()
for d in cp.devices: d.use=True
sc.cycles.device='GPU'
r=sc.render
r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.color_depth='8'; r.image_settings.compression=15
sc.frame_start=1; sc.frame_end=150; r.fps=30
r.use_overwrite=True; r.use_placeholder=False
a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
acts=[o.name for o in bpy.data.objects if o.animation_data and o.animation_data.action]
print("ANIMATED",len(acts),flush=True)
if a and a[0]=='test':
    r.resolution_x=r.resolution_y=800; sc.cycles.samples=96
    for f in map(int,a[2].split(',')):
        sc.frame_set(f); r.filepath=f"{a[1]}/navy_{f:03d}.png"; bpy.ops.render.render(write_still=True)
    print("TEST_END",flush=True)
else:
    r.resolution_x=r.resolution_y=1600; r.resolution_percentage=100
    r.filepath='//render/seq-navy/box_####'
    print("RENDER_START",sc.cycles.samples,r.filepath,flush=True)
    bpy.ops.render.render(animation=True)
    print("RENDER_END",flush=True)
