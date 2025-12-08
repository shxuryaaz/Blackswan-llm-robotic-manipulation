"""
Offline tests for UR3 controller tools.

These tests validate:
    - Tool definitions are properly structured
    - Tool execution works without errors
    - Basic validation functions operate correctly

Note: These tests do NOT require ROS2 or Gemini API access.
"""

import pytest
from typing import Dict, Any, List

from ur3_controller.defined_tools import get_defined_tools, get_tool_by_name
from ur3_controller.ur3_controller_node import UR3Controller
from ur3_controller.utils.safety_utils import (
    clamp_position,
    safe_height_above_object,
    is_valid_object_name,
    validate_position
)


def test_get_defined_tools_returns_list():
    """Test that get_defined_tools returns a non-empty list."""
    tools = get_defined_tools()
    assert isinstance(tools, list)
    assert len(tools) > 0


def test_tool_structure():
    """Test that each tool has required fields: name, description, parameters."""
    tools = get_defined_tools()
    
    for tool in tools:
        assert "name" in tool, f"Tool missing 'name': {tool}"
        assert "description" in tool, f"Tool missing 'description': {tool}"
        assert "parameters" in tool, f"Tool missing 'parameters': {tool}"
        
        assert isinstance(tool["name"], str)
        assert isinstance(tool["description"], str)
        assert isinstance(tool["parameters"], dict)


def test_get_tool_by_name():
    """Test that get_tool_by_name retrieves tools correctly."""
    tool = get_tool_by_name("safe_pick_and_place")
    assert tool["name"] == "safe_pick_and_place"
    
    with pytest.raises(ValueError):
        get_tool_by_name("nonexistent_tool")


def test_ur3_controller_methods():
    """Test that UR3Controller methods execute without errors."""
    # Note: This test requires rclpy, so we skip if not available
    try:
        import rclpy
        rclpy.init()
        controller = UR3Controller()
        
        # Test individual methods
        controller.move_above_object("test_object", 15.0)
        controller.grab_object("test_object")
        controller.place_on_target("target")
        controller.safe_pick_and_place("obj", "target")
        
        rclpy.shutdown()
    except ImportError:
        pytest.skip("rclpy not available for testing")


def test_execute_tool_call():
    """Test that execute_tool_call dispatches correctly."""
    try:
        import rclpy
        rclpy.init()
        controller = UR3Controller()
        
        # Test each tool type
        controller.execute_tool_call("move_above_object", {"obj_name": "test", "height": 15.0})
        controller.execute_tool_call("grab_object", {"obj_name": "test"})
        controller.execute_tool_call("place_on_target", {"target_name": "target"})
        controller.execute_tool_call("safe_pick_and_place", {"obj_name": "obj", "target_name": "target"})
        
        # Unknown tool should return False
        result = controller.execute_tool_call("unknown_tool", {})
        assert result == False
        
        rclpy.shutdown()
    except ImportError:
        pytest.skip("rclpy not available for testing")


def test_clamp_position():
    """Test that clamp_position constrains coordinates to workspace bounds."""
    from ur3_controller.utils.safety_utils import (
        WORKSPACE_X_MIN, WORKSPACE_X_MAX,
        WORKSPACE_Y_MIN, WORKSPACE_Y_MAX,
        WORKSPACE_Z_MIN, WORKSPACE_Z_MAX
    )
    
    # Test values within bounds
    x, y, z = clamp_position(100.0, 200.0, 300.0)
    assert WORKSPACE_X_MIN <= x <= WORKSPACE_X_MAX
    assert WORKSPACE_Y_MIN <= y <= WORKSPACE_Y_MAX
    assert WORKSPACE_Z_MIN <= z <= WORKSPACE_Z_MAX
    
    # Test values outside bounds (should be clamped)
    x, y, z = clamp_position(1000.0, -1000.0, -100.0)
    assert x == WORKSPACE_X_MAX
    assert y == WORKSPACE_Y_MIN
    assert z == WORKSPACE_Z_MIN


def test_safe_height_above_object():
    """Test that safe_height_above_object returns valid offset."""
    offset = safe_height_above_object()
    assert isinstance(offset, float)
    assert offset > 0
    
    # Test with custom offset
    custom_offset = safe_height_above_object(20.0)
    assert custom_offset == 20.0
    
    # Test with negative offset (should use default)
    default_offset = safe_height_above_object(-5.0)
    assert default_offset > 0


def test_is_valid_object_name():
    """Test that is_valid_object_name validates correctly."""
    allowed = ["red cube", "bowl", "plate"]
    
    assert is_valid_object_name("red cube", allowed) == True
    assert is_valid_object_name("bowl", allowed) == True
    assert is_valid_object_name("nonexistent", allowed) == False
    assert is_valid_object_name("", allowed) == False
    
    # Test case insensitivity
    assert is_valid_object_name("RED CUBE", allowed) == True
    assert is_valid_object_name("  red cube  ", allowed) == True


def test_validate_position():
    """Test that validate_position returns correct validation result."""
    is_valid, warning = validate_position(100.0, 200.0, 300.0)
    assert is_valid == True
    
    # Test with out-of-bounds position (should clamp and warn)
    is_valid, warning = validate_position(1000.0, 200.0, 300.0)
    assert is_valid == True
    assert "clamped" in warning.lower()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
