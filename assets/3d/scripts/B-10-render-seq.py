import bpy
sc=bpy.context.scene
cp=bpy.context.preferences.addons['cycles'].preferences
cp.compute_device_type='METAL'; cp.get_devices()
for d in cp.devices: d.use=True
sc.cycles.device='GPU'
r=sc.render
r.resolution_x=r.resolution_y=1600; r.resolution_percentage=100
r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.color_depth='8'; r.image_settings.compression=15
sc.frame_start=1; sc.frame_end=150; r.fps=30
r.filepath='//render/seq/box_####'
r.use_overwrite=True; r.use_placeholder=False
if bpy.data.filepath.endswith('box-mailer.blend'): bpy.ops.wm.save_mainfile()
print("RENDER_START",sc.cycles.samples,r.filepath,flush=True)
bpy.ops.render.render(animation=True)
print("RENDER_END",flush=True)
