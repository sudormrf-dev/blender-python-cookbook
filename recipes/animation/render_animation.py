"""Render single frames or full animations with different engines."""
from __future__ import annotations



def render_frame(output_path: str, frame: int = 1) -> None:
    """Render a single frame to an image file.

    Args:
        output_path: Output file path for the rendered image.
        frame: Frame number to render.
    """
    import bpy

    bpy.context.scene.frame_set(frame)
    bpy.context.scene.render.filepath = output_path
    bpy.ops.render.render(write_still=True)


def render_animation(output_dir: str, start: int = 1, end: int = 250) -> None:
    """Render a frame range as an animation.

    Args:
        output_dir: Directory for output frames.
        start: First frame to render.
        end: Last frame to render.
    """
    import bpy
    import os

    bpy.context.scene.render.filepath = os.path.join(output_dir, "frame_")
    bpy.context.scene.frame_start = start
    bpy.context.scene.frame_end = end
    bpy.ops.render.render(animation=True)


def setup_eevee_render() -> None:
    """Configure the scene to use Blender's EEVEE render engine.

    Note: In Blender 4.0+, EEVEE was replaced by EEVEE Next. The engine
    identifier changed from ``BLENDER_EEVEE`` to ``BLENDER_EEVEE_NEXT``.
    This function uses the 4.x identifier. If you need Blender 3.x
    compatibility, use ``BLENDER_EEVEE`` instead.
    """
    import bpy

    bpy.context.scene.render.engine = "BLENDER_EEVEE_NEXT"


def setup_cycles_render(samples: int = 128) -> None:
    """Configure the scene to use Cycles render engine.

    Args:
        samples: Number of render samples (higher = better quality, slower).
    """
    import bpy

    bpy.context.scene.render.engine = "CYCLES"
    bpy.context.scene.cycles.samples = samples
