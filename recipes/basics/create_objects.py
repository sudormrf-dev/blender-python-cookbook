"""Create and manipulate basic 3D objects with Blender Python API."""
from __future__ import annotations

from typing import Any


def create_cube(
    name: str = "Cube",
    location: tuple[float, float, float] = (0.0, 0.0, 0.0),
    size: float = 1.0,
) -> Any:
    """Create a cube mesh object in the active scene.

    Args:
        name: Object name in the scene.
        location: XYZ coordinates for placement.
        size: Uniform scale factor.

    Returns:
        The created Blender object.

    Example:
        >>> cube = create_cube("MyCube", location=(1, 0, 0), size=2)
    """
    import bpy
    bpy.ops.mesh.primitive_cube_add(size=size, location=location)
    obj = bpy.context.active_object
    obj.name = name
    return obj


def create_sphere(
    name: str = "Sphere",
    location: tuple[float, float, float] = (0.0, 0.0, 0.0),
    radius: float = 1.0,
    segments: int = 32,
) -> Any:
    """Create a UV sphere in the scene.

    Args:
        name: Object name.
        location: XYZ placement.
        radius: Sphere radius.
        segments: Number of segments (detail level).

    Returns:
        The created Blender object.
    """
    import bpy
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, segments=segments, location=location)
    obj = bpy.context.active_object
    obj.name = name
    return obj


def create_cylinder(
    name: str = "Cylinder",
    location: tuple[float, float, float] = (0.0, 0.0, 0.0),
    radius: float = 1.0,
    depth: float = 2.0,
) -> Any:
    """Create a cylinder in the scene.

    Args:
        name: Object name.
        location: XYZ placement.
        radius: Cylinder radius.
        depth: Cylinder height.

    Returns:
        The created Blender object.
    """
    import bpy
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    return obj


def create_plane(
    name: str = "Plane",
    location: tuple[float, float, float] = (0.0, 0.0, 0.0),
    size: float = 2.0,
) -> Any:
    """Create a plane in the scene.

    Args:
        name: Object name.
        location: XYZ placement.
        size: Plane dimensions.

    Returns:
        The created Blender object.
    """
    import bpy
    bpy.ops.mesh.primitive_plane_add(size=size, location=location)
    obj = bpy.context.active_object
    obj.name = name
    return obj
