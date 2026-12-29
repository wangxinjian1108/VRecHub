# Scene utilities

All commands are optional. Run `scene COMMAND --help` for options. The working Python is
`/opt/envs/scene/bin/python` (PyAV, geometry libraries, `pxr`); `bpy` runs in Blender's own
Python via `blender -b --factory-startup --python-exit-code 1 --python script.py`.
Use `/workspace` for writable projects and `/assets_lib` for externally mounted assets.

```bash
scene frames clip.mp4 refs --indices 0 30 60
scene inspect scene.blend state.json --frame 1
scene check scene.blend audit.json
scene preview scene.blend front.png --camera Camera --frame 1 --width 960
scene preview scene.blend overview.png --view iso
scene compare refs/000000.png front.png pair.png
scene compare refs/000000.png front.png overlay.png --overlay 0.5
scene export scene.blend exports/take01 --animation
```

Video indices are zero-based in decoded order. Blender frames are the project's actual frame
numbers. Align them by time (`refs/seconds.json`), framing, and aspect ratio before comparison.
The `world` matrix maps local to Blender world coordinates; matrix rows are serialized in order.
Camera -Z looks forward, +Y is up. `--view top` and `--view iso` temporarily frame the mesh bounds.
Cycles uses `--device OPTIX` by default. Select `CUDA` or `CPU` explicitly if needed.

`check` and `export` flag scale, rotation, missing UVs, open edges and external images.
`--strict` treats warnings as errors. Fix issues in a copy; the tools never save over the project.
`frames` and `export` require a new output directory. Consume only completed export folders
with `READY`, ignoring hidden staging directories. Keep the sidecar textures with `scene.usdc`.
USD is checked with `pxr` for Z up, meters, meshes and dependency paths. `--format glb` and
`--format fbx` only check creation and nonzero size after the Blender audit. Verify materials,
units and camera framing again in the target UE project. No inference models or UE engine included.
