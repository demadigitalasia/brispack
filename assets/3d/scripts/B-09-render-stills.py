import bpy,time
sc=bpy.context.scene
cp=bpy.context.preferences.addons['cycles'].preferences
cp.compute_device_type='METAL'; cp.get_devices()
for d in cp.devices: d.use=True
sc.cycles.device='GPU'
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
sc.render.resolution_x=sc.render.resolution_y=2400
for f,n in ((25,'hero-closed'),(90,'hero-open'),(150,'hero-dieline')):
    sc.frame_set(f); sc.render.filepath=f'/private/tmp/claude-501/s/043234617389/scratchpad/b7/stills/{n}.png'
    t=time.time(); bpy.ops.render.render(write_still=True); print("DONE",n,round(time.time()-t,1),flush=True)
