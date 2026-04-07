"""Manage Blender collections for organizing scene objects."""
from __future__ import annotations

from typing import Any


def create_collection(name: str) -> Any:
    """Create a new collection and link it to the scene.

    Args:
        name: Collection name.

    Returns:
        The created Blender collection.
    """
    import bpy

    collection = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(collection)
    return collection


def move_to_collection(obj: Any, collection_name: str) -> None:
    """Move an object to a named collection.

    Args:
        obj: Blender object to move.
        collection_name: Target collection name.
    """
    import bpy

    target = bpy.data.collections.get(collection_name)
    if target is None:
        target = create_collection(collection_name)
    for col in obj.users_collection:
        col.objects.unlink(obj)
    target.objects.link(obj)


def list_collections() -> list[str]:
    """List all collection names in the current scene.

    Returns:
        List of collection name strings.
    """
    import bpy

    return [col.name for col in bpy.data.collections]
