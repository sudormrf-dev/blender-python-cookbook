"""Transform operations for Blender objects — move, rotate, scale, duplicate."""
from __future__ import annotations

import math
from typing import Any


def move_object(obj: Any, x: float, y: float, z: float) -> None:
    """Move an object to an absolute position.

    Args:
        obj: Blender object to move.
        x: X coordinate.
        y: Y coordinate.
        z: Z coordinate.
    """
    obj.location = (x, y, z)


def rotate_object(obj: Any, x: float, y: float, z: float) -> None:
    """Rotate an object using degrees (converted to radians).

    Args:
        obj: Blender object to rotate.
        x: Rotation around X axis in degrees.
        y: Rotation around Y axis in degrees.
        z: Rotation around Z axis in degrees.
    """
    obj.rotation_euler = (math.radians(x), math.radians(y), math.radians(z))


def scale_object(obj: Any, sx: float, sy: float, sz: float) -> None:
    """Scale an object on each axis.

    Args:
        obj: Blender object to scale.
        sx: Scale factor on X axis.
        sy: Scale factor on Y axis.
        sz: Scale factor on Z axis.
    """
    obj.scale = (sx, sy, sz)


def duplicate_object(obj: Any, offset: tuple[float, float, float] = (2.0, 0.0, 0.0)) -> Any:
    """Duplicate an object with an offset.

    Args:
        obj: Blender object to duplicate.
        offset: XYZ offset from the original object.

    Returns:
        The duplicated Blender object.
    """
    import bpy

    new_obj = obj.copy()
    new_obj.data = obj.data.copy()
    new_obj.location = (
        obj.location[0] + offset[0],
        obj.location[1] + offset[1],
        obj.location[2] + offset[2],
    )
    bpy.context.collection.objects.link(new_obj)
    return new_obj
