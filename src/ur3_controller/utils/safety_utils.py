"""
Safety utilities for UR3 controller.

This module provides safety checks and workspace constraints to prevent
the robot from moving to invalid positions or performing unsafe operations.
"""

from typing import List, Tuple


# Workspace bounds (in millimeters, relative to robot base)
# Calibrated for UR3 standard reach
WORKSPACE_X_MIN = -500.0
WORKSPACE_X_MAX = 500.0
WORKSPACE_Y_MIN = -500.0
WORKSPACE_Y_MAX = 500.0
WORKSPACE_Z_MIN = 0.0
WORKSPACE_Z_MAX = 600.0

# Default safety offsets
DEFAULT_HEIGHT_OFFSET_MM = 10.0  # Default height above object for safe moves


def clamp_position(x: float, y: float, z: float) -> Tuple[float, float, float]:
    """
    Clamp a target position to ensure it stays within defined workspace bounds.
    
    This function prevents the robot from attempting to move to positions
    outside its physical workspace, which could cause errors or unsafe behavior.
    
    Args:
        x: Target X coordinate (mm)
        y: Target Y coordinate (mm)
        z: Target Z coordinate (mm)
        
    Returns:
        Tuple[float, float, float]: Clamped (x, y, z) coordinates
        
    Example:
        >>> x, y, z = clamp_position(1000.0, -200.0, 50.0)
        >>> # x will be clamped to WORKSPACE_X_MAX, y and z remain valid
    """
    clamped_x = max(WORKSPACE_X_MIN, min(WORKSPACE_X_MAX, x))
    clamped_y = max(WORKSPACE_Y_MIN, min(WORKSPACE_Y_MAX, y))
    clamped_z = max(WORKSPACE_Z_MIN, min(WORKSPACE_Z_MAX, z))
    
    return (clamped_x, clamped_y, clamped_z)


def safe_height_above_object(default_offset: float = DEFAULT_HEIGHT_OFFSET_MM) -> float:
    """
    Return a default height offset for "move above object" moves.
    
    This offset is used when the LLM calls move_above_object to ensure
    the end-effector is positioned safely above an object before attempting
    to pick or place it, reducing collision risk.
    
    Args:
        default_offset: Optional override for default offset (in mm)
        
    Returns:
        float: Height offset in millimeters
        
    Example:
        >>> offset = safe_height_above_object()
        >>> # Use offset when calculating position above object
    """
    if default_offset < 0:
        return DEFAULT_HEIGHT_OFFSET_MM
    return default_offset


def is_valid_object_name(name: str, allowed_objects: List[str]) -> bool:
    """
    Validate that an object name is in the allowed list.
    
    This utility helps prevent the LLM from attempting to interact with
    objects that don't exist in the scene, which would cause execution errors.
    
    Args:
        name: Object name to validate
        allowed_objects: List of valid object names in the current scene
        
    Returns:
        bool: True if name is in allowed_objects, False otherwise
        
    Example:
        >>> valid = is_valid_object_name("red cube", ["red cube", "bowl", "plate"])
        >>> # Returns True if "red cube" is in the list
    """
    if not name or not isinstance(name, str):
        return False
    
    normalized_name = name.strip().lower()
    normalized_allowed = [obj.strip().lower() for obj in allowed_objects]
    
    return normalized_name in normalized_allowed


def validate_position(x: float, y: float, z: float) -> Tuple[bool, str]:
    """
    Validate a position and return whether it's safe and any warning message.
    
    Args:
        x: X coordinate
        y: Y coordinate
        z: Z coordinate
        
    Returns:
        Tuple[bool, str]: (is_valid, warning_message)
        - is_valid: True if position is within workspace bounds
        - warning_message: Empty string if valid, warning if clamped
    """
    clamped_x, clamped_y, clamped_z = clamp_position(x, y, z)
    
    if (clamped_x != x or clamped_y != y or clamped_z != z):
        return (True, f"Position clamped to workspace bounds: ({clamped_x}, {clamped_y}, {clamped_z})")
    
    return (True, "")

