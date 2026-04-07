"""Tests for headless rendering utilities."""
from recipes.batch_processing.headless_render import get_headless_command, get_batch_render_script


def test_headless_command():
    cmd = get_headless_command("scene.blend", "script.py", "out.png", frame=5)
    assert "blender" in cmd
    assert "-b" in cmd
    assert "scene.blend" in cmd
    assert "5" in cmd


def test_headless_command_default_frame():
    cmd = get_headless_command("s.blend", "r.py", "o.png")
    assert "1" in cmd


def test_batch_render_script():
    script = get_batch_render_script("/tmp/renders", 1, 100)
    assert "bpy.ops.render.render" in script
    assert "/tmp/renders" in script
    assert "frame_start = 1" in script
    assert "frame_end = 100" in script
