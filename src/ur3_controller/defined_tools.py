"""
Tool definitions for LLM (Gemini) integration.

Defines the manipulation primitives available to the language model.
"""

from typing import Any, Dict, List


TOOLS = [
    {
        "name": "move_above_object",
        "description": "Move the end effector to a safe vertical offset above the specified object. Used before grasping or placing to avoid surface collisions.",
        "parameters": {
            "obj_name": "string",
            "height": "float"
        }
    },
    {
        "name": "grab_object",
        "description": "Close gripper on given object. Assumes robot is already aligned above item.",
        "parameters": {
            "obj_name": "string"
        }
    },
    {
        "name": "place_on_target",
        "description": "Open gripper to release item directly above target surface.",
        "parameters": {
            "target_name": "string"
        }
    },
    {
        "name": "safe_pick_and_place",
        "description": "Perform entire manipulation routine with collision-avoidance. Approach above object → grasp → re-orient above target → place.",
        "parameters": {
            "obj_name": "string",
            "target_name": "string"
        }
    }
]


def get_defined_tools() -> List[Dict[str, Any]]:
    """Return tool definitions for LLM."""
    return TOOLS


def get_tool_by_name(tool_name: str) -> Dict[str, Any]:
    """Get a specific tool definition by name."""
    for tool in TOOLS:
        if tool["name"] == tool_name:
            return tool
    raise ValueError(f"Tool '{tool_name}' not found")
