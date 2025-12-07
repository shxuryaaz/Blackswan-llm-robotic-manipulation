# defined_tools.py
# Tool definitions for the UR3 robotic arm controller

TOOLS = [
    {
        "name": "get_object_pose",
        "description": "Get the current 3D position and orientation of an object in the workspace. Use this to locate objects before manipulating them.",
        "parameters": {
            "type": "object",
            "properties": {
                "object_name": {
                    "type": "string",
                    "description": "Name of the object (e.g., 'red cube', 'blue cube', 'bread', 'bowl')"
                }
            },
            "required": ["object_name"]
        }
    },
    {
        "name": "move_to_position",
        "description": "Move the end effector to a specific XYZ position with optional orientation. Use for precise positioning.",
        "parameters": {
            "type": "object",
            "properties": {
                "x": {
                    "type": "number",
                    "description": "X coordinate in cm"
                },
                "y": {
                    "type": "number",
                    "description": "Y coordinate in cm"
                },
                "z": {
                    "type": "number",
                    "description": "Z coordinate in cm"
                },
                "orientation": {
                    "type": "array",
                    "items": {"type": "number"},
                    "description": "Optional orientation as [roll, pitch, yaw] in radians. Default is downward facing."
                }
            },
            "required": ["x", "y", "z"]
        }
    },
    {
        "name": "move_above_object",
        "description": "Move the end effector to a position directly above an object at a safe height (15cm above). Use this before picking up or dropping objects to avoid collisions.",
        "parameters": {
            "type": "object",
            "properties": {
                "object_name": {
                    "type": "string",
                    "description": "Name of the object to move above"
                },
                "height_offset": {
                    "type": "number",
                    "description": "Height above object in cm (default: 15)"
                }
            },
            "required": ["object_name"]
        }
    },
    {
        "name": "move_to_object",
        "description": "Move the end effector directly to an object's position for pickup. Use this after moving above the object.",
        "parameters": {
            "type": "object",
            "properties": {
                "object_name": {
                    "type": "string",
                    "description": "Name of the object to move to"
                },
                "z_offset": {
                    "type": "number",
                    "description": "Vertical offset from object center in cm (default: 0). Use positive values to approach from above."
                }
            },
            "required": ["object_name"]
        }
    },
    {
        "name": "pick_up_object",
        "description": "Complete sequence to pick up an object: move above it, descend to it, close gripper, and lift. Use this for grabbing objects from the table.",
        "parameters": {
            "type": "object",
            "properties": {
                "object_name": {
                    "type": "string",
                    "description": "Name of the object to pick up"
                }
            },
            "required": ["object_name"]
        }
    },
    {
        "name": "place_object_on",
        "description": "Place the currently held object on top of another object or surface. Moves above target, descends carefully, releases gripper, and retracts.",
        "parameters": {
            "type": "object",
            "properties": {
                "target_object": {
                    "type": "string",
                    "description": "Name of the object or surface to place on (e.g., 'plate', 'stove', 'bowl')"
                },
                "z_offset": {
                    "type": "number",
                    "description": "Height above target to release in cm (default: 5)"
                }
            },
            "required": ["target_object"]
        }
    },
    {
        "name": "drop_object_above",
        "description": "Drop the currently held object from above a target location. Useful for placing items into containers like bowls.",
        "parameters": {
            "type": "object",
            "properties": {
                "target_object": {
                    "type": "string",
                    "description": "Name of the target location"
                },
                "drop_height": {
                    "type": "number",
                    "description": "Height above target to release from in cm (default: 10)"
                }
            },
            "required": ["target_object"]
        }
    },
    {
        "name": "close_gripper",
        "description": "Close the gripper to grab an object. Use when the end effector is positioned at an object.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "open_gripper",
        "description": "Open the gripper to release an object. Use when you want to drop or place the held object.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "move_relative",
        "description": "Move the end effector relative to its current position. Useful for small adjustments or stacking operations.",
        "parameters": {
            "type": "object",
            "properties": {
                "dx": {
                    "type": "number",
                    "description": "Change in X position in cm"
                },
                "dy": {
                    "type": "number",
                    "description": "Change in Y position in cm"
                },
                "dz": {
                    "type": "number",
                    "description": "Change in Z position in cm"
                }
            },
            "required": ["dx", "dy", "dz"]
        }
    },
    {
        "name": "press_button",
        "description": "Press a button by moving above it, descending to press, and retracting. Complete sequence for button pressing tasks.",
        "parameters": {
            "type": "object",
            "properties": {
                "button_name": {
                    "type": "string",
                    "description": "Name of the button to press (typically 'button')"
                }
            },
            "required": ["button_name"]
        }
    },
    {
        "name": "stack_objects",
        "description": "Stack one object on top of another by picking up the first object and carefully placing it on the second.",
        "parameters": {
            "type": "object",
            "properties": {
                "object_to_stack": {
                    "type": "string",
                    "description": "Name of object to place on top"
                },
                "base_object": {
                    "type": "string",
                    "description": "Name of object to stack upon"
                }
            },
            "required": ["object_to_stack", "base_object"]
        }
    },
    {
        "name": "get_held_object",
        "description": "Check what object is currently held by the gripper. Returns object name or None.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "wait_for_motion_complete",
        "description": "Wait until the arm finishes its current movement before proceeding. Use between operations that must complete sequentially.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "move_to_home",
        "description": "Move the arm to its home/starting position. Use at the beginning or end of tasks.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]
