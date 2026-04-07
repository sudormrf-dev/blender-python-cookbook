"""Scene setup utilities — camera, lighting, HDRI, render resolution."""
from __future__ import annotations

from typing import Any


def setup_camera(
    location: tuple[float, float, float] = (7.0, -6.0, 5.0),
    target: tuple[float, float, float] = (0.0, 0.0, 0.0),
) -> Any:
    """Add a camera and point it at a target location.

    Args:
        location: Camera XYZ position.
        target: XYZ point the camera should look at.

    Returns:
        The created camera object.
    """
    import bpy

    bpy.ops.object.camera_add(location=location)
    cam = bpy.context.active_object
    constraint = cam.constraints.new(type="TRACK_TO")
    empty = bpy.data.objects.new("CameraTarget", None)
    bpy.context.collection.objects.link(empty)
    empty.location = target
    constraint.target = empty
    constraint.track_axis = "TRACK_NEGATIVE_Z"
    constraint.up_axis = "UP_Y"
    bpy.context.scene.camera = cam
    return cam


def add_sun_light(
    location: tuple[float, float, float] = (5.0, 5.0, 10.0),
    energy: float = 5.0,
) -> Any:
    """Add a sun light to the scene.

    Args:
        location: Light XYZ position.
        energy: Light intensity.

    Returns:
        The created light object.
    """
    import bpy

    bpy.ops.object.light_add(type="SUN", location=location)
    light = bpy.context.active_object
    light.data.energy = energy
    return light


def setup_hdri(hdri_path: str) -> None:
    """Set up an HDRI environment map for lighting.

    Args:
        hdri_path: File path to the .hdr or .exr file.
    """
    import bpy

    world = bpy.context.scene.world
    if world is None:
        world = bpy.data.worlds.new("World")
        bpy.context.scene.world = world
    world.use_nodes = True
    nodes = world.node_tree.nodes
    links = world.node_tree.links
    nodes.clear()
    bg = nodes.new(type="ShaderNodeBackground")
    env = nodes.new(type="ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(hdri_path)
    output = nodes.new(type="ShaderNodeOutputWorld")
    links.new(env.outputs["Color"], bg.inputs["Color"])
    links.new(bg.outputs["Background"], output.inputs["Surface"])


def set_render_resolution(width: int = 1920, height: int = 1080) -> None:
    """Set the render output resolution.

    Args:
        width: Image width in pixels.
        height: Image height in pixels.
    """
    import bpy

    bpy.context.scene.render.resolution_x = width
    bpy.context.scene.render.resolution_y = height
