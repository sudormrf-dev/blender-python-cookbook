"""Tests for materials recipe — mock bpy."""
import sys
from unittest.mock import MagicMock
import pytest


@pytest.fixture(autouse=True)
def mock_bpy():
    mock = MagicMock()
    # For create_diffuse_material: mat.node_tree.nodes.get returns a mock node
    mat_mock = MagicMock()
    bsdf_mock = MagicMock()
    mat_mock.node_tree.nodes.get.return_value = bsdf_mock
    mock.data.materials.new.return_value = mat_mock

    sys.modules["bpy"] = mock
    yield mock
    del sys.modules["bpy"]


def test_create_diffuse_material(mock_bpy):
    from recipes.basics.materials import create_diffuse_material

    create_diffuse_material("TestMat", (1.0, 0.0, 0.0, 1.0))
    mock_bpy.data.materials.new.assert_called_once_with(name="TestMat")
    # use_nodes should be set to True
    mat_obj = mock_bpy.data.materials.new.return_value
    assert mat_obj.use_nodes is True


def test_create_diffuse_material_defaults(mock_bpy):
    from recipes.basics.materials import create_diffuse_material

    create_diffuse_material()
    mock_bpy.data.materials.new.assert_called_once_with(name="DiffuseMaterial")


def test_apply_material_empty_slots():
    from recipes.basics.materials import apply_material

    obj = MagicMock()
    obj.data.materials.__bool__ = lambda self: False
    obj.data.materials.__len__ = lambda self: 0
    material = MagicMock()
    apply_material(obj, material)
    obj.data.materials.append.assert_called_once_with(material)


def test_apply_material_existing_slot():
    from recipes.basics.materials import apply_material

    obj = MagicMock()
    obj.data.materials.__bool__ = lambda self: True
    obj.data.materials.__len__ = lambda self: 1
    material = MagicMock()
    apply_material(obj, material)
    obj.data.materials.__setitem__.assert_called_once_with(0, material)


def test_create_emission_material(mock_bpy):
    from recipes.basics.materials import create_emission_material

    create_emission_material("Glow", (1.0, 0.5, 0.0, 1.0), strength=10.0)
    mock_bpy.data.materials.new.assert_called_once_with(name="Glow")
    mat_obj = mock_bpy.data.materials.new.return_value
    assert mat_obj.use_nodes is True
    mat_obj.node_tree.nodes.clear.assert_called_once()
