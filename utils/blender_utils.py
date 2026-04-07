"""Shared utilities for Blender Python recipes."""
from __future__ import annotations

from typing import Any


def clear_scene() -> None:
    """Remove all objects from the current Blender scene."""
    import bpy
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()


def get_object_by_name(name: str) -> Any:
    """Get a Blender object by name.

    Args:
        name: Object name in the scene.

    Returns:
        Blender object, or None if not found.
    """
    import bpy
    return bpy.data.objects.get(name)


def set_render_engine(engine: str = "CYCLES") -> None:
    """Set the render engine.

    Args:
        engine: Render engine name ('CYCLES', 'BLENDER_EEVEE_NEXT', 'BLENDER_WORKBENCH').
    """
    import bpy
    bpy.context.scene.render.engine = engine
