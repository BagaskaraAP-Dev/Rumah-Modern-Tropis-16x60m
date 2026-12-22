# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""blender -b model.blend --python render.py -- <out_dir> <percent> <samples> [CAM_01 ...]"""
import os, sys, time
import bpy
args = sys.argv[sys.argv.index("--") + 1:]
out_dir, pct, spp = args[0], int(args[1]), int(args[2])
want = args[3:]
sc = bpy.context.scene
prefs = bpy.context.preferences.addons["cycles"].preferences
dev = "NONE"
for t in ("CUDA", "OPTIX"):
    try:
        prefs.compute_device_type = t
        prefs.get_devices()
        gpus = [d for d in prefs.devices if d.type == t]
        if gpus:
            for d in prefs.devices:
                d.use = d.type == t
            dev = t
            break
    except Exception as e:
        print("device", t, e)
sc.cycles.device = "GPU" if dev != "NONE" and prefs.has_active_device() else "CPU"
print("DEVICE", dev, sc.cycles.device)
sc.render.resolution_percentage = pct
sc.cycles.samples = spp
os.makedirs(out_dir, exist_ok=True)
NAMES = {"CAM_01": "01_Front_Gate_16m_and_Facade", "CAM_02": "02_Aerial_Masterplan_16x60m",
         "CAM_03": "03_Modern_House_CloseUp_2F", "CAM_04": "04_Backyard_and_Orchard_View"}
for ob in sorted([o for o in bpy.data.objects if o.type == "CAMERA"], key=lambda o: o.name):
    key = ob.name[:6]
    if want and key not in want:
        continue
    sc.camera = ob
    sc.render.filepath = os.path.join(out_dir, NAMES[key] + ".png")
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print("RENDER", key, f"{time.time()-t0:.0f}s", sc.render.filepath)
