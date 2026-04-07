"""Generate synthetic ML training datasets using Blender rendering."""
from __future__ import annotations

import random
import tempfile


def generate_object_dataset(
    object_types: list[str],
    n_samples: int = 100,
    output_dir: str | None = None,
) -> list[str]:
    """Generate a dataset of rendered object images with randomized conditions.

    Args:
        object_types: List of primitive types ('cube', 'sphere', 'cylinder').
        n_samples: Number of images to generate.
        output_dir: Directory for output images.

    Returns:
        List of rendered image file paths.
    """
    import bpy
    import os

    if output_dir is None:
        output_dir = os.path.join(tempfile.gettempdir(), "blender_dataset")
    os.makedirs(output_dir, exist_ok=True)
    outputs = []
    creators = {
        "cube": lambda: bpy.ops.mesh.primitive_cube_add(size=random.uniform(0.5, 2.0)),
        "sphere": lambda: bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(0.5, 2.0)),
        "cylinder": lambda: bpy.ops.mesh.primitive_cylinder_add(radius=random.uniform(0.5, 1.5)),
    }
    for i in range(n_samples):
        bpy.ops.object.select_all(action="SELECT")
        bpy.ops.object.delete()
        obj_type = random.choice(object_types)
        creators[obj_type]()
        randomize_camera_angle()
        randomize_lighting()
        filepath = os.path.join(output_dir, f"{obj_type}_{i:04d}.png")
        bpy.context.scene.render.filepath = filepath
        bpy.ops.render.render(write_still=True)
        outputs.append(filepath)
    return outputs


def randomize_camera_angle() -> None:
    """Randomize the active camera position on a sphere around the origin."""
    import bpy
    import math

    cam = bpy.context.scene.camera
    if cam is None:
        return
    theta = random.uniform(0, 2 * math.pi)
    phi = random.uniform(math.pi / 6, math.pi / 3)
    r = random.uniform(4.0, 8.0)
    cam.location = (
        r * math.sin(phi) * math.cos(theta),
        r * math.sin(phi) * math.sin(theta),
        r * math.cos(phi),
    )


def randomize_lighting() -> None:
    """Randomize the energy and color temperature of the first sun light."""
    import bpy

    for obj in bpy.data.objects:
        if obj.type == "LIGHT":
            obj.data.energy = random.uniform(1.0, 10.0)
            break
