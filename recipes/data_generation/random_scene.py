"""Generate random scenes with scattered objects for testing and prototyping."""
from __future__ import annotations

import random
from typing import Any


def create_random_scene(n_objects: int = 10, seed: int | None = None) -> list[Any]:
    """Create a scene with randomly placed primitive objects.

    Args:
        n_objects: Number of random objects to create.
        seed: Random seed for reproducibility.

    Returns:
        List of created Blender objects.
    """
    import bpy

    if seed is not None:
        random.seed(seed)

    primitives = [
        lambda loc: bpy.ops.mesh.primitive_cube_add(location=loc),
        lambda loc: bpy.ops.mesh.primitive_uv_sphere_add(location=loc),
        lambda loc: bpy.ops.mesh.primitive_cylinder_add(location=loc),
        lambda loc: bpy.ops.mesh.primitive_cone_add(location=loc),
    ]

    objects = []
    for _ in range(n_objects):
        loc = (
            random.uniform(-5, 5),
            random.uniform(-5, 5),
            random.uniform(0, 3),
        )
        create_fn = random.choice(primitives)
        create_fn(loc)
        obj = bpy.context.active_object
        obj.scale = (
            random.uniform(0.3, 1.5),
            random.uniform(0.3, 1.5),
            random.uniform(0.3, 1.5),
        )
        objects.append(obj)
    return objects


def scatter_objects(
    object_type: str = "cube",
    count: int = 20,
    area_size: float = 10.0,
) -> list[Any]:
    """Scatter copies of a primitive type across an area.

    Args:
        object_type: Primitive type ('cube', 'sphere', 'cylinder', 'cone').
        count: Number of objects to scatter.
        area_size: Size of the scattering area (centered on origin).

    Returns:
        List of created Blender objects.
    """
    import bpy

    creators = {
        "cube": bpy.ops.mesh.primitive_cube_add,
        "sphere": bpy.ops.mesh.primitive_uv_sphere_add,
        "cylinder": bpy.ops.mesh.primitive_cylinder_add,
        "cone": bpy.ops.mesh.primitive_cone_add,
    }
    create_fn = creators.get(object_type, bpy.ops.mesh.primitive_cube_add)
    half = area_size / 2
    objects = []
    for _ in range(count):
        loc = (
            random.uniform(-half, half),
            random.uniform(-half, half),
            0.0,
        )
        create_fn(location=loc)
        objects.append(bpy.context.active_object)
    return objects
