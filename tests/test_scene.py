"""Tests for scene management recipes — mock bpy."""
import sys
from unittest.mock import MagicMock
import pytest


@pytest.fixture(autouse=True)
def mock_bpy():
    mock = MagicMock()
    mock.context.active_object = MagicMock()
    mock.context.active_object.name = "TestObject"
    mock.data.objects.new.return_value = MagicMock()
    sys.modules["bpy"] = mock
    yield mock
    del sys.modules["bpy"]


# ── scene_setup ──────────────────────────────────────────────


def test_setup_camera(mock_bpy):
    from recipes.scene_management.scene_setup import setup_camera

    setup_camera(location=(1, 2, 3), target=(0, 0, 0))
    mock_bpy.ops.object.camera_add.assert_called_once_with(location=(1, 2, 3))
    # Should set scene camera
    assert mock_bpy.context.scene.camera is not None


# ── transforms ───────────────────────────────────────────────


def test_move_object():
    from recipes.basics.transforms import move_object

    obj = MagicMock()
    move_object(obj, 1.0, 2.0, 3.0)
    assert obj.location == (1.0, 2.0, 3.0)


def test_rotate_object():
    import math
    from recipes.basics.transforms import rotate_object

    obj = MagicMock()
    rotate_object(obj, 90.0, 0.0, 45.0)
    rx, ry, rz = obj.rotation_euler
    assert abs(rx - math.radians(90)) < 1e-9
    assert abs(rz - math.radians(45)) < 1e-9


def test_scale_object():
    from recipes.basics.transforms import scale_object

    obj = MagicMock()
    scale_object(obj, 2.0, 3.0, 4.0)
    assert obj.scale == (2.0, 3.0, 4.0)


def test_duplicate_object(mock_bpy):
    from recipes.basics.transforms import duplicate_object

    obj = MagicMock()
    obj.location = [1.0, 0.0, 0.0]
    new_data = MagicMock()
    obj.copy.return_value = MagicMock(data=new_data)
    obj.data.copy.return_value = new_data
    duplicate_object(obj, offset=(5.0, 0.0, 0.0))
    obj.copy.assert_called_once()
    mock_bpy.context.collection.objects.link.assert_called_once()


def test_add_sun_light(mock_bpy):
    from recipes.scene_management.scene_setup import add_sun_light

    add_sun_light(location=(5, 5, 10), energy=3.0)
    mock_bpy.ops.object.light_add.assert_called_once_with(type="SUN", location=(5, 5, 10))
    mock_bpy.context.active_object.data.energy = 3.0


def test_set_render_resolution(mock_bpy):
    from recipes.scene_management.scene_setup import set_render_resolution

    set_render_resolution(800, 600)
    assert mock_bpy.context.scene.render.resolution_x == 800
    assert mock_bpy.context.scene.render.resolution_y == 600


def test_setup_hdri(mock_bpy):
    from recipes.scene_management.scene_setup import setup_hdri

    # Ensure world exists
    mock_bpy.context.scene.world = MagicMock()
    setup_hdri("/path/to/env.hdr")
    mock_bpy.data.images.load.assert_called_once_with("/path/to/env.hdr")


# ── collections ──────────────────────────────────────────────


def test_create_collection(mock_bpy):
    from recipes.scene_management.collections import create_collection

    create_collection("MyCollection")
    mock_bpy.data.collections.new.assert_called_once_with("MyCollection")


def test_move_to_collection_existing(mock_bpy):
    from recipes.scene_management.collections import move_to_collection

    target_col = MagicMock()
    mock_bpy.data.collections.get.return_value = target_col
    obj = MagicMock()
    col1 = MagicMock()
    obj.users_collection = [col1]

    move_to_collection(obj, "Props")
    col1.objects.unlink.assert_called_once_with(obj)
    target_col.objects.link.assert_called_once_with(obj)


def test_list_collections(mock_bpy):
    from recipes.scene_management.collections import list_collections

    c1 = MagicMock()
    c1.name = "Collection1"
    c2 = MagicMock()
    c2.name = "Collection2"
    mock_bpy.data.collections.__iter__ = lambda self: iter([c1, c2])

    result = list_collections()
    assert result == ["Collection1", "Collection2"]
