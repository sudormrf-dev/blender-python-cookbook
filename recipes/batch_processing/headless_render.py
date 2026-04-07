"""Headless rendering from command line — no Blender GUI needed."""
from __future__ import annotations


def get_headless_command(
    blend_file: str,
    script: str,
    output: str,
    frame: int = 1,
) -> list[str]:
    """Build command for headless Blender rendering.

    Args:
        blend_file: Path to .blend file.
        script: Path to Python script to execute.
        output: Output path for rendered image.
        frame: Frame number to render.

    Returns:
        Command as list of strings for subprocess.

    Example:
        >>> cmd = get_headless_command("scene.blend", "render.py", "out.png")
        >>> # subprocess.run(cmd)
    """
    return [
        "blender", "-b", blend_file,
        "--python", script,
        "-o", output,
        "-f", str(frame),
    ]


def get_batch_render_script(
    output_dir: str,
    start_frame: int = 1,
    end_frame: int = 250,
) -> str:
    """Generate a Python script for batch rendering inside Blender.

    Args:
        output_dir: Directory for rendered frames.
        start_frame: First frame to render.
        end_frame: Last frame to render.

    Returns:
        Python script as string.
    """
    return f'''
import bpy
import os
os.makedirs("{output_dir}", exist_ok=True)
scene = bpy.context.scene
scene.render.filepath = os.path.join("{output_dir}", "frame_")
scene.frame_start = {start_frame}
scene.frame_end = {end_frame}
bpy.ops.render.render(animation=True)
'''
