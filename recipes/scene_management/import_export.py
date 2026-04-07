"""Import and export 3D files in various formats."""
from __future__ import annotations



def export_obj(filepath: str, selected_only: bool = False) -> None:
    """Export scene or selection to OBJ format.

    Args:
        filepath: Output .obj file path.
        selected_only: If True, export only selected objects.
    """
    import bpy

    bpy.ops.wm.obj_export(filepath=filepath, export_selected_objects=selected_only)


def export_fbx(filepath: str) -> None:
    """Export scene to FBX format.

    Args:
        filepath: Output .fbx file path.
    """
    import bpy

    bpy.ops.export_scene.fbx(filepath=filepath)


def export_glb(filepath: str) -> None:
    """Export scene to glTF binary (.glb) format.

    Args:
        filepath: Output .glb file path.
    """
    import bpy

    bpy.ops.export_scene.gltf(filepath=filepath, export_format="GLB")


def import_obj(filepath: str) -> None:
    """Import an OBJ file into the scene.

    Args:
        filepath: Path to .obj file to import.
    """
    import bpy

    bpy.ops.wm.obj_import(filepath=filepath)
