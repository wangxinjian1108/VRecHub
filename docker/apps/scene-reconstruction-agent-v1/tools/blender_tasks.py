import json
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector


def matrix(value):
    return [list(row) for row in value]


def bounds(obj):
    return [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]


def inspect(scene):
    render = scene.render
    graph = bpy.context.evaluated_depsgraph_get()
    objects = []
    for original in scene.objects:
        obj = original.evaluated_get(graph)
        item = dict(name=obj.name, type=obj.type, parent=obj.parent.name if obj.parent else None,
                    world=matrix(obj.matrix_world), dimensions=list(obj.dimensions),
                    hide_render=obj.hide_render, materials=[s.name for s in obj.material_slots])
        if obj.type == 'MESH':
            item['world_bbox'] = [list(p) for p in bounds(obj)]
        if obj.type == 'CAMERA':
            cam = obj.data
            item['camera'] = dict(type=cam.type, lens_mm=cam.lens, sensor_fit=cam.sensor_fit,
                                  sensor_mm=[cam.sensor_width, cam.sensor_height],
                                  shift=[cam.shift_x, cam.shift_y], ortho_scale=cam.ortho_scale,
                                  world_to_camera=matrix(obj.matrix_world.inverted_safe()))
        objects.append(item)
    return dict(frame=scene.frame_current, meters_per_unit=scene.unit_settings.scale_length,
                resolution=[render.resolution_x, render.resolution_y], percentage=render.resolution_percentage,
                pixel_aspect=[render.pixel_aspect_x, render.pixel_aspect_y],
                active_camera=scene.camera.name if scene.camera else None, objects=objects)


def audit(scene):
    errors, warnings, meshes = [], [], []
    graph = bpy.context.evaluated_depsgraph_get()
    for image in bpy.data.images:
        if not image.users or image.source not in {'FILE', 'MOVIE', 'TILED', 'SEQUENCE'} or image.packed_files:
            continue
        path = bpy.path.abspath(image.filepath, library=image.library)
        if image.source in {'TILED', 'SEQUENCE'}:
            warnings.append(f'check tiles or sequence manually: {path}')
        elif not Path(path).is_file():
            errors.append(f'missing image: {path}')
        else:
            warnings.append(f'external image: {path}')
    for original in scene.objects:
        if original.type != 'MESH' or original.hide_render:
            continue
        obj = original.evaluated_get(graph)
        mesh = obj.data
        bm = bmesh.new()
        try:
            bm.from_mesh(mesh)
            count = sum(not edge.is_manifold for edge in bm.edges)
        finally:
            bm.free()
        meshes.append(dict(name=obj.name, faces=len(mesh.polygons), nonmanifold_edges=count,
                           uv_channels=len(mesh.uv_layers)))
        if not mesh.polygons or abs(obj.matrix_world.to_3x3().determinant()) < 1e-12:
            errors.append(f'{obj.name}: empty mesh or singular transform')
        if not mesh.uv_layers:
            warnings.append(f'{obj.name}: missing UVs')
        if count:
            warnings.append(f'{obj.name}: {count} non-manifold edges')
        if any(abs(v - 1) > 1e-5 for v in obj.scale) or obj.matrix_world.is_negative:
            warnings.append(f'{obj.name}: unapplied scale or mirrored world transform')
        if obj.matrix_basis.to_quaternion().angle > 1e-5:
            warnings.append(f'{obj.name}: unapplied rotation')
    if not meshes:
        errors.append('no renderable mesh')
    return dict(errors=errors, warnings=warnings, meshes=meshes)


def overview(scene, view):
    graph = bpy.context.evaluated_depsgraph_get()
    points = [p for obj in scene.objects if obj.type == 'MESH' and not obj.hide_render
              for p in bounds(obj.evaluated_get(graph))]
    if not points:
        raise ValueError('no meshes for overview')
    center = Vector([(min(axis) + max(axis)) / 2 for axis in zip(*points)])
    radius = max(0.01, max((p - center).length for p in points))
    direction = Vector((0, 0, 1) if view == 'top' else (1, -1, 2 ** 0.5)).normalized()
    data = bpy.data.cameras.new('Overview')
    data.type = 'ORTHO'
    data.ortho_scale = 2.2 * radius
    data.clip_start, data.clip_end = 0.01 * radius, 10 * radius
    cam = bpy.data.objects.new('Overview', data)
    scene.collection.objects.link(cam)
    cam.location = center + direction * (3 * radius)
    cam.rotation_euler = (-direction).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = cam
    scene.render.resolution_x = scene.render.resolution_y = 512
    scene.render.pixel_aspect_x = scene.render.pixel_aspect_y = 1


def preview(scene, args, output):
    if args['view']:
        overview(scene, args['view'])
    elif args['camera']:
        scene.camera = scene.objects[args['camera']]
    if not scene.camera or scene.camera.type != 'CAMERA':
        raise ValueError('no active camera; select --camera or --view')
    render = scene.render
    render.engine = 'CYCLES'
    device = args['device']
    scene.cycles.device = 'CPU' if device == 'CPU' else 'GPU'
    if device != 'CPU':
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type = device
        prefs.refresh_devices()
        for d in prefs.devices:
            d.use = d.type == device
        enabled = [d.name for d in prefs.devices if d.use]
        if not enabled:
            raise RuntimeError(f'{device} not available; check GPU allocation or pass --device CPU')
        print(device, enabled, flush=True)
    scene.cycles.samples = args['samples']
    scene.cycles.use_denoising = False
    render.use_border = render.use_compositing = render.use_sequencer = False
    render.resolution_y = round(render.resolution_y * args['width'] / render.resolution_x)
    render.resolution_x, render.resolution_percentage = args['width'], 100
    render.image_settings.file_format = 'PNG'
    render.filepath = str(output)
    return bpy.ops.render.render(write_still=True)


def export(args, output):
    common = dict(filepath=str(output), check_existing=False)
    if args['format'] == 'usdc':
        return bpy.ops.wm.usd_export(**common, export_animation=args['animation'],
                                     export_textures=True, relative_paths=True,
                                     convert_scene_units='METERS', generate_preview_surface=True)
    if args['format'] == 'glb':
        return bpy.ops.export_scene.gltf(**common, export_format='GLB', use_visible=True,
                                         export_cameras=True, export_animations=args['animation'])
    return bpy.ops.export_scene.fbx(**common, use_visible=True, add_leaf_bones=False,
                                    axis_forward='-Y', axis_up='Z', apply_unit_scale=True,
                                    path_mode='COPY', embed_textures=True, bake_anim=args['animation'])


def main(args):
    scene = bpy.context.scene
    if args.get('frame') is not None:
        scene.frame_set(args['frame'])
    output = Path(args['output'])
    command = args['command']
    if command == 'inspect':
        output.write_text(json.dumps(inspect(scene), indent=2, ensure_ascii=False))
        return
    if command == 'preview':
        status = preview(scene, args, output)
    else:
        report = audit(scene)
        report_path = output if command == 'check' else output.with_name('audit.json')
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False))
        if report['errors'] or (args['strict'] and report['warnings']):
            raise ValueError(report['errors'] + report['warnings'])
        if command == 'check':
            return
        status = export(args, output)
    if 'FINISHED' not in status or not output.is_file():
        raise RuntimeError(f'{command} failed: {status}')


main(json.loads(sys.argv[sys.argv.index('--') + 1]))
