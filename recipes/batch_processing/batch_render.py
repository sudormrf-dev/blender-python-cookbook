"""Batch rendering utilities for generating multiple renders programmatically."""
from __future__ import annotations

from typing import Any


def batch_render_scenes(
    scene_configs: list[dict[str, Any]],
    output_dir: str,
) -> list[str]:
    """Render multiple scene configurations in batch.

    Each config dict should contain keys like 'name', 'objects', 'camera_location'.

    Args:
        scene_configs: List of scene configuration dictionaries.
        output_dir: Base directory for rendered outputs.

    Returns:
        List of output file paths.
    """
    import bpy
    import os

    os.makedirs(output_dir, exist_ok=True)
    outputs = []
    for i, config in enumerate(scene_configs):
        name = config.get("name", f"scene_{i:03d}")
        filepath = os.path.join(output_dir, f"{name}.png")
        bpy.context.scene.render.filepath = filepath
        bpy.ops.render.render(write_still=True)
        outputs.append(filepath)
    return outputs


def generate_color_variations(
    base_object: Any,
    colors: list[tuple[float, float, float, float]],
    output_dir: str,
) -> list[str]:
    """Render an object with different material colors.

    Args:
        base_object: Blender object to apply colors to.
        colors: List of RGBA color tuples.
        output_dir: Directory for rendered images.

    Returns:
        List of output file paths.
    """
    import bpy
    import os

    os.makedirs(output_dir, exist_ok=True)
    outputs = []
    for i, color in enumerate(colors):
        mat = bpy.data.materials.new(name=f"ColorVar_{i}")
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            bsdf.inputs["Base Color"].default_value = color
        if base_object.data.materials:
            base_object.data.materials[0] = mat
        else:
            base_object.data.materials.append(mat)
        filepath = os.path.join(output_dir, f"color_{i:03d}.png")
        bpy.context.scene.render.filepath = filepath
        bpy.ops.render.render(write_still=True)
        outputs.append(filepath)
    return outputs
