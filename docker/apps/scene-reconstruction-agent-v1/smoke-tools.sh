#!/usr/bin/env bash
set -euo pipefail
cd "$(mktemp -d)"
blender -b --factory-startup --python-exit-code 1 --python-expr '
import bpy
bpy.context.scene.frame_end = 3
bpy.ops.wm.save_as_mainfile(filepath="cube.blend")
bpy.data.objects["Cube"].scale.x = -2
bpy.ops.wm.save_as_mainfile(filepath="scaled.blend")'
ffmpeg -nostdin -loglevel error -f lavfi -i testsrc2=s=128x72:r=3:d=1 clip.mp4
scene frames clip.mp4 frames --indices 0 2
scene inspect cube.blend objects.json
jq -e '.objects[] | select(.name == "Cube") | .dimensions == [2,2,2]' objects.json
scene preview cube.blend camera.png --device CPU --width 128 --samples 1
scene compare frames/000002.png camera.png overlay.png --overlay 0.5
scene check cube.blend audit.json --strict
scene export cube.blend bundle --animation
jq -e '.usd.meshes == 1 and .usd.metersPerUnit == 1 and .usd.upAxis == "Z"' bundle/manifest.json
test -f bundle/READY
if scene export scaled.blend invalid --strict; then exit 1; fi
test ! -e invalid
for format in glb fbx; do
    scene export cube.blend "$format" --format "$format"
    test -s "$format/scene.$format"
done
