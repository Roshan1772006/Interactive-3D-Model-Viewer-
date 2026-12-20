import bpy
import json
import os
import sys


PAYLOAD = json.loads('{"request_id": "oxygen-20260326t164722z", "generated_at": "2026-03-26T16:47:22+00:00", "object_name": "Oxygen", "output_format": "glb", "export_path": "D:\\\\coding\\\\Portfolio\\\\exports\\\\oxygen-20260326T164722Z.glb", "web_optimized": true, "level_of_detail": "medium", "material": {"name": "energy", "base_rgba": [0.30980392156862746, 0.7647058823529411, 0.9686274509803922, 1.0], "accent_rgba": [1.0, 0.7176470588235294, 0.30196078431372547, 1.0], "metallic": 0.05, "roughness": 0.35000000000000003, "transmission": 0.0, "specular": 0.5}, "specification": {"model_overview": {"object_name": "Oxygen", "category": "element", "requested_shape": "atom", "resolved_shape": "atom", "preset_used": "periodic-element", "style": "futuristic", "level_of_detail": "medium", "limitations": ["This model uses an educational Bohr-style shell visualization.", "Electron positions are illustrative and not true quantum probability clouds.", "Shell counts are derived from an Aufbau-based filling approximation."]}, "base_geometry": {"primitive_strategy": "nucleus + orbit rings + electron spheres", "dimensions": {"width": 2.191, "height": 2.191, "depth": 2.191}, "subdivisions": 1, "modifiers": ["Smooth shading on orbit rings and electron spheres."]}, "component_list": [{"name": "nucleus", "primitive": "sphere", "dimensions": {"width": 0.349, "height": 0.349, "depth": 0.349}, "position": {"x": 0.0, "y": 0.0, "z": 0.0}, "material_slot": "base", "segments": 16, "shade_smooth": true, "notes": "Central nucleus placeholder for atomic number 8."}, {"name": "shell_1", "primitive": "torus", "dimensions": {"width": 0.874, "height": 0.055, "depth": 0.874}, "position": {"x": 0.0, "y": 0.0, "z": 0.0}, "material_slot": "accent", "segments": 20, "shade_smooth": true, "notes": "Electron shell 1 with 2 electrons."}, {"name": "electron_1_1", "primitive": "sphere", "dimensions": {"width": 0.122, "height": 0.122, "depth": 0.122}, "position": {"x": 0.437, "y": 0.0, "z": 0.0}, "material_slot": "accent", "segments": 16, "shade_smooth": true, "notes": "Illustrative electron 1 on shell 1."}, {"name": "electron_1_2", "primitive": "sphere", "dimensions": {"width": 0.122, "height": 0.122, "depth": 0.122}, "position": {"x": -0.437, "y": 0.0, "z": 0.0}, "material_slot": "accent", "segments": 16, "shade_smooth": true, "notes": "Illustrative electron 2 on shell 1."}, {"name": "shell_2", "primitive": "torus", "dimensions": {"width": 1.748, "height": 0.055, "depth": 1.748}, "position": {"x": 0.0, "y": 0.0, "z": 0.0}, "material_slot": "accent", "segments": 20, "shade_smooth": true, "notes": "Electron shell 2 with 6 electrons."}, {"name": "electron_2_1", "primitive": "sphere", "dimensions": {"width": 0.122, "height": 0.122, "depth": 0.122}, "position": {"x": 0.874, "y": 0.0, "z": 0.0}, "material_slot": "accent", "segments": 16, "shade_smooth": true, "notes": "Illustrative electron 1 on shell 2."}, {"name": "electron_2_2", "primitive": "sphere", "dimensions": {"width": 0.122, "height": 0.122, "depth": 0.122}, "position": {"x": 0.437, "y": 0.757, "z": 0.026}, "material_slot": "accent", "segments": 16, "shade_smooth": true, "notes": "Illustrative electron 2 on shell 2."}, {"name": "electron_2_3", "primitive": "sphere", "dimensions": {"width": 0.122, "height": 0.122, "depth": 0.122}, "position": {"x": -0.437, "y": 0.757, "z": -0.026}, "material_slot": "accent", "segments": 16, "shade_smooth": true, "notes": "Illustrative electron 3 on shell 2."}, {"name": "electron_2_4", "primitive": "sphere", "dimensions": {"width": 0.122, "height": 0.122, "depth": 0.122}, "position": {"x": -0.874, "y": 0.0, "z": -0.0}, "material_slot": "accent", "segments": 16, "shade_smooth": true, "notes": "Illustrative electron 4 on shell 2."}, {"name": "electron_2_5", "primitive": "sphere", "dimensions": {"width": 0.122, "height": 0.122, "depth": 0.122}, "position": {"x": -0.437, "y": -0.757, "z": 0.026}, "material_slot": "accent", "segments": 16, "shade_smooth": true, "notes": "Illustrative electron 5 on shell 2."}, {"name": "electron_2_6", "primitive": "sphere", "dimensions": {"width": 0.122, "height": 0.122, "depth": 0.122}, "position": {"x": 0.437, "y": -0.757, "z": -0.026}, "material_slot": "accent", "segments": 16, "shade_smooth": true, "notes": "Illustrative electron 6 on shell 2."}], "material_mapping": {"material_name": "energy atom shader", "base_color": "#4fc3f7", "accent_color": "#ffb74d", "metallic": 0.05, "roughness": 0.35000000000000003, "transmission": 0.0, "specular": 0.5, "notes": "Oxygen (O) uses the primary color for the nucleus and the secondary color for shells and electrons."}, "texture_mapping": {"texture_type": "glossy", "uv_strategy": "procedural_orbital_layout", "scale_hint": 0.8, "notes": ["Atom mode uses simple colored materials instead of texture images.", "Atomic number 8 is distributed across shells [2, 6]."]}, "polygon_complexity_recommendation": {"estimated_triangle_budget": 4424, "target_subdivisions": 1, "notes": ["More detail increases sphere segments for electrons and the nucleus.", "Heavy elements create more electron meshes, so GLB is recommended for preview workflows."]}, "rendering_notes": ["Element selected: Oxygen (O), atomic number 8.", "Electron shell distribution: [2, 6].", "A centered camera and balanced studio lighting make the atom readable from multiple angles."], "export_notes": {"output_format": "glb", "web_optimized": true, "notes": ["GLB is the easiest format for web preview of atom models.", "OBJ and STL export geometry only and do not preserve the educational material color coding reliably."]}, "preview_metadata": {"model_center": {"x": 0.0, "y": 0.0, "z": 0.0}, "approximate_scale": 2.191, "bounding_box": {"width": 2.191, "height": 2.191, "depth": 2.191}, "recommended_camera_distance": 5.258}}}')


def purge_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)

    for collection in (bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras):
        for block in list(collection):
            if getattr(block, "users", 0) == 0:
                collection.remove(block)


def set_bsdf_input(node, socket_names, value):
    for socket_name in socket_names:
        socket = node.inputs.get(socket_name)
        if socket is not None:
            socket.default_value = value
            return


def make_material(name, rgba, metallic, roughness, transmission, specular):
    material = bpy.data.materials.new(name=name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    principled = nodes.get("Principled BSDF")
    set_bsdf_input(principled, ["Base Color"], rgba)
    set_bsdf_input(principled, ["Metallic"], metallic)
    set_bsdf_input(principled, ["Roughness"], roughness)
    set_bsdf_input(principled, ["Specular IOR Level", "Specular"], specular)

    if transmission > 0:
        set_bsdf_input(principled, ["Transmission Weight", "Transmission"], transmission)
        material.blend_method = "BLEND"
        material.shadow_method = "HASHED"

    return material


def assign_material(obj, material):
    if obj.data.materials:
        obj.data.materials[0] = material
    else:
        obj.data.materials.append(material)


def primitive_from_component(component):
    primitive = component["primitive"]
    dims = component["dimensions"]
    pos = component["position"]
    segments = component.get("segments") or 20

    if primitive == "cube":
        bpy.ops.mesh.primitive_cube_add(size=1, location=(pos["x"], pos["y"], pos["z"]))
    elif primitive == "cylinder":
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=segments,
            radius=0.5,
            depth=1,
            location=(pos["x"], pos["y"], pos["z"]),
        )
    elif primitive == "sphere":
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=max(12, segments),
            ring_count=max(8, segments // 2),
            radius=0.5,
            location=(pos["x"], pos["y"], pos["z"]),
        )
    elif primitive == "cone":
        bpy.ops.mesh.primitive_cone_add(
            vertices=segments,
            radius1=0.5,
            radius2=0.0,
            depth=1,
            location=(pos["x"], pos["y"], pos["z"]),
        )
    elif primitive == "plane":
        bpy.ops.mesh.primitive_plane_add(size=1, location=(pos["x"], pos["y"], pos["z"]))
    elif primitive == "torus":
        max_diameter = max(dims["width"], dims["depth"], 0.05)
        bpy.ops.mesh.primitive_torus_add(
            major_radius=max_diameter / 4,
            minor_radius=max(dims["height"], 0.01) / 2,
            major_segments=max(24, segments),
            minor_segments=max(10, segments // 2),
            location=(pos["x"], pos["y"], pos["z"]),
        )
    else:
        bpy.ops.mesh.primitive_cube_add(size=1, location=(pos["x"], pos["y"], pos["z"]))

    obj = bpy.context.active_object
    obj.name = component["name"]

    if primitive == "plane":
        obj.scale = (
            max(dims["width"], 0.01),
            max(dims["height"], 0.01),
            1,
        )
    elif primitive == "torus":
        major_scale = max(dims["width"], dims["depth"], 0.05)
        obj.scale = (
            max(dims["width"], 0.01) / major_scale,
            max(dims["depth"], 0.01) / major_scale,
            1,
        )
    else:
        obj.scale = (
            max(dims["width"], 0.01),
            max(dims["depth"], 0.01),
            max(dims["height"], 0.01),
        )

    if component.get("shade_smooth", True) and primitive in {"cylinder", "sphere", "cone", "torus"}:
        bpy.ops.object.shade_smooth()

    return obj


def add_lighting():
    bpy.ops.object.light_add(type="SUN", location=(4, -4, 6))
    sun = bpy.context.active_object
    sun.data.energy = 2.5

    bpy.ops.object.light_add(type="AREA", location=(-3, 3, 4))
    area = bpy.context.active_object
    area.data.energy = 1200
    area.data.shape = "RECTANGLE"
    area.data.size = 3
    area.data.size_y = 2

    bpy.context.scene.render.engine = "BLENDER_EEVEE"
    bpy.context.scene.eevee.taa_render_samples = 32


def export_model(filepath, output_format):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    bpy.ops.object.select_all(action="SELECT")

    if output_format == "glb":
        bpy.ops.export_scene.gltf(filepath=filepath, export_format="GLB", use_selection=True)
    elif output_format == "gltf":
        bpy.ops.export_scene.gltf(filepath=filepath, export_format="GLTF_SEPARATE", use_selection=True)
    elif output_format == "obj":
        if hasattr(bpy.ops.wm, "obj_export"):
            bpy.ops.wm.obj_export(filepath=filepath, export_selected_objects=True)
        else:
            bpy.ops.export_scene.obj(filepath=filepath, use_selection=True)
    elif output_format == "stl":
        if hasattr(bpy.ops.wm, "stl_export"):
            bpy.ops.wm.stl_export(filepath=filepath, export_selected_objects=True)
        else:
            bpy.ops.export_mesh.stl(filepath=filepath, use_selection=True)
    else:
        raise ValueError(f"Unsupported output format: {output_format}")


def resolve_export_path():
    args = sys.argv
    if "--" in args:
        extra_args = args[args.index("--") + 1 :]
        if extra_args:
            return extra_args[0]
    return PAYLOAD["export_path"]


def main():
    purge_scene()
    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 1.0

    base_mat = make_material(
        "BaseMaterial",
        PAYLOAD["material"]["base_rgba"],
        PAYLOAD["material"]["metallic"],
        PAYLOAD["material"]["roughness"],
        PAYLOAD["material"]["transmission"],
        PAYLOAD["material"]["specular"],
    )
    accent_mat = make_material(
        "AccentMaterial",
        PAYLOAD["material"]["accent_rgba"],
        min(1.0, PAYLOAD["material"]["metallic"] * 0.85),
        min(1.0, PAYLOAD["material"]["roughness"] + 0.08),
        max(0.0, PAYLOAD["material"]["transmission"] * 0.25),
        PAYLOAD["material"]["specular"],
    )

    for component in PAYLOAD["specification"]["component_list"]:
        obj = primitive_from_component(component)
        assign_material(obj, accent_mat if component.get("material_slot") == "accent" else base_mat)

    add_lighting()
    bpy.ops.object.select_all(action="SELECT")
    export_model(resolve_export_path(), PAYLOAD["output_format"])
    print(f"Exported model to {resolve_export_path()}")


if __name__ == "__main__":
    main()
