"""Tests for recipe modules — mocked bpy, no real Blender needed."""
import pytest
import sys
from unittest.mock import MagicMock


# Mock bpy module since it's only available inside Blender
@pytest.fixture(autouse=True)
def mock_bpy():
    mock = MagicMock()
    mock.context.active_object = MagicMock()
    mock.context.active_object.name = "TestObject"
    mock.data.objects.get = MagicMock(return_value=MagicMock())
    sys.modules["bpy"] = mock
    yield mock
    del sys.modules["bpy"]


def test_create_cube(mock_bpy):
    from recipes.basics.create_objects import create_cube
    create_cube("TestCube", (1, 2, 3), size=2.0)
    mock_bpy.ops.mesh.primitive_cube_add.assert_called_once_with(size=2.0, location=(1, 2, 3))


def test_create_sphere(mock_bpy):
    from recipes.basics.create_objects import create_sphere
    create_sphere("TestSphere", radius=3.0)
    mock_bpy.ops.mesh.primitive_uv_sphere_add.assert_called_once()


def test_create_cylinder(mock_bpy):
    from recipes.basics.create_objects import create_cylinder
    create_cylinder("Cyl", depth=5.0)
    mock_bpy.ops.mesh.primitive_cylinder_add.assert_called_once()


def test_create_plane(mock_bpy):
    from recipes.basics.create_objects import create_plane
    create_plane()
    mock_bpy.ops.mesh.primitive_plane_add.assert_called_once()


def test_clear_scene(mock_bpy):
    from utils.blender_utils import clear_scene
    clear_scene()
    mock_bpy.ops.object.select_all.assert_called_with(action="SELECT")
    mock_bpy.ops.object.delete.assert_called()


def test_get_object_by_name(mock_bpy):
    from utils.blender_utils import get_object_by_name
    get_object_by_name("Cube")
    mock_bpy.data.objects.get.assert_called_with("Cube")


def test_set_render_engine(mock_bpy):
    from utils.blender_utils import set_render_engine
    set_render_engine("BLENDER_EEVEE_NEXT")
    assert mock_bpy.context.scene.render.engine == "BLENDER_EEVEE_NEXT"
