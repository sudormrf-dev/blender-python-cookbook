"""Create and apply materials to Blender objects."""
from __future__ import annotations

from typing import Any


def create_diffuse_material(
    name: str = "DiffuseMaterial",
    color_rgba: tuple[float, float, float, float] = (0.8, 0.8, 0.8, 1.0),
) -> Any:
    """Create a diffuse (Principled BSDF) material.

    Args:
        name: Material name.
        color_rgba: Base color as (R, G, B, A) with values 0.0-1.0.

    Returns:
        The created Blender material.
    """
    import bpy

    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = color_rgba
    return mat


def apply_material(obj: Any, material: Any) -> None:
    """Apply a material to an object.

    Args:
        obj: Blender object to apply the material to.
        material: Blender material to apply.
    """
    if obj.data.materials:
        obj.data.materials[0] = material
    else:
        obj.data.materials.append(material)


def create_emission_material(
    name: str = "EmissionMaterial",
    color: tuple[float, float, float, float] = (1.0, 1.0, 1.0, 1.0),
    strength: float = 5.0,
) -> Any:
    """Create an emission material.

    Args:
        name: Material name.
        color: Emission color as (R, G, B, A).
        strength: Emission strength.

    Returns:
        The created Blender material.
    """
    import bpy

    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    nodes.clear()
    emission = nodes.new(type="ShaderNodeEmission")
    emission.inputs["Color"].default_value = color
    emission.inputs["Strength"].default_value = strength
    output = nodes.new(type="ShaderNodeOutputMaterial")
    mat.node_tree.links.new(emission.outputs["Emission"], output.inputs["Surface"])
    return mat
