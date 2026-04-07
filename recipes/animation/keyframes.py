"""Keyframe animation utilities for Blender objects."""
from __future__ import annotations

import math
from typing import Any


def add_location_keyframe(
    obj: Any,
    frame: int,
    location: tuple[float, float, float],
) -> None:
    """Insert a location keyframe on an object at a given frame.

    Args:
        obj: Blender object to animate.
        frame: Frame number for the keyframe.
        location: XYZ position at this frame.
    """
    obj.location = location
    obj.keyframe_insert(data_path="location", frame=frame)


def add_rotation_keyframe(
    obj: Any,
    frame: int,
    rotation: tuple[float, float, float],
) -> None:
    """Insert a rotation keyframe (degrees) on an object at a given frame.

    Args:
        obj: Blender object to animate.
        frame: Frame number for the keyframe.
        rotation: XYZ rotation in degrees.
    """
    obj.rotation_euler = (
        math.radians(rotation[0]),
        math.radians(rotation[1]),
        math.radians(rotation[2]),
    )
    obj.keyframe_insert(data_path="rotation_euler", frame=frame)


def create_bounce_animation(
    obj: Any,
    height: float = 3.0,
    frames: int = 60,
) -> None:
    """Create a simple bounce animation on the Z axis.

    Args:
        obj: Blender object to animate.
        height: Maximum bounce height.
        frames: Total number of frames for one bounce cycle.
    """
    mid = frames // 2
    add_location_keyframe(obj, 1, (obj.location[0], obj.location[1], 0.0))
    add_location_keyframe(obj, mid, (obj.location[0], obj.location[1], height))
    add_location_keyframe(obj, frames, (obj.location[0], obj.location[1], 0.0))
