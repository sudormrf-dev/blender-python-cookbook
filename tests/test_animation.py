"""Tests for animation and batch processing recipes — mock bpy."""
import math
import sys
from unittest.mock import MagicMock
import pytest


@pytest.fixture(autouse=True)
def mock_bpy():
    mock = MagicMock()
    mock.context.active_object = MagicMock()
    sys.modules["bpy"] = mock
    yield mock
    del sys.modules["bpy"]


# ── keyframes ────────────────────────────────────────────────


def test_add_location_keyframe():
    from recipes.animation.keyframes import add_location_keyframe

    obj = MagicMock()
    add_location_keyframe(obj, frame=10, location=(1.0, 2.0, 3.0))
    assert obj.location == (1.0, 2.0, 3.0)
    obj.keyframe_insert.assert_called_once_with(data_path="location", frame=10)


def test_add_rotation_keyframe():
    from recipes.animation.keyframes import add_rotation_keyframe

    obj = MagicMock()
    add_rotation_keyframe(obj, frame=20, rotation=(90.0, 0.0, 45.0))
    rx, ry, rz = obj.rotation_euler
    assert abs(rx - math.radians(90)) < 1e-9
    assert abs(ry - 0.0) < 1e-9
    assert abs(rz - math.radians(45)) < 1e-9
    obj.keyframe_insert.assert_called_once_with(data_path="rotation_euler", frame=20)


def test_create_bounce_animation():
    from recipes.animation.keyframes import create_bounce_animation

    obj = MagicMock()
    obj.location = (0.0, 0.0, 0.0)
    create_bounce_animation(obj, height=5.0, frames=60)
    # Should insert 3 keyframes
    assert obj.keyframe_insert.call_count == 3


# ── render_animation ─────────────────────────────────────────


def test_render_frame(mock_bpy):
    from recipes.animation.render_animation import render_frame

    render_frame("/out/frame.png", frame=42)
    mock_bpy.context.scene.frame_set.assert_called_once_with(42)
    assert mock_bpy.context.scene.render.filepath == "/out/frame.png"
    mock_bpy.ops.render.render.assert_called_once_with(write_still=True)


def test_render_animation(mock_bpy):
    from recipes.animation.render_animation import render_animation

    render_animation("/out/frames", start=1, end=100)
    assert mock_bpy.context.scene.frame_start == 1
    assert mock_bpy.context.scene.frame_end == 100
    mock_bpy.ops.render.render.assert_called_once_with(animation=True)


def test_setup_eevee_render(mock_bpy):
    from recipes.animation.render_animation import setup_eevee_render

    setup_eevee_render()
    assert mock_bpy.context.scene.render.engine == "BLENDER_EEVEE_NEXT"


def test_setup_cycles_render(mock_bpy):
    from recipes.animation.render_animation import setup_cycles_render

    setup_cycles_render(samples=256)
    assert mock_bpy.context.scene.render.engine == "CYCLES"
    assert mock_bpy.context.scene.cycles.samples == 256


# ── batch_render ─────────────────────────────────────────────


def test_batch_render_scenes(mock_bpy, tmp_path):
    from recipes.batch_processing.batch_render import batch_render_scenes

    configs = [
        {"name": "scene_a"},
        {"name": "scene_b"},
    ]
    outputs = batch_render_scenes(configs, str(tmp_path / "renders"))
    assert len(outputs) == 2
    assert mock_bpy.ops.render.render.call_count == 2
    assert "scene_a.png" in outputs[0]
    assert "scene_b.png" in outputs[1]


def test_generate_color_variations(mock_bpy, tmp_path):
    from recipes.batch_processing.batch_render import generate_color_variations

    obj = MagicMock()
    obj.data.materials.__bool__ = lambda self: False
    obj.data.materials.__len__ = lambda self: 0

    colors = [
        (1.0, 0.0, 0.0, 1.0),
        (0.0, 1.0, 0.0, 1.0),
    ]
    outputs = generate_color_variations(obj, colors, str(tmp_path / "colors"))
    assert len(outputs) == 2
    assert mock_bpy.ops.render.render.call_count == 2
