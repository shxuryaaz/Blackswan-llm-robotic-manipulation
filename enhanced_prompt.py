# gemini_interface.py - Enhanced Prompt
# Add this enhanced prompt to your gemini_interface.py

def create_enhanced_prompt(task_prompt: str, tools_json: str) -> str:
    """
    Enhanced prompt with better guidance for the LLM
    """
    
    prompt = f"""
You are a robotic arm planning system that controls a UR3 6-DOF arm through structured tool calls.

WORKSPACE INFORMATION:
- Coordinate system: X-forward, Y-left, Z-up (see coordinate frame)
- Starting position: X=30.62cm, Y=13.07cm, Z=35.81cm
- Object dimensions: Cubes are 10x10x10cm, sandwich materials are 20x20x2.4cm
- Safe operation height: 15cm above objects
- Gripper: Can grab/release objects

AVAILABLE TOOLS:
{tools_json}

CRITICAL RULES FOR TOOL SELECTION:
1. ALWAYS use composite tools when available (pick_up_object, place_object_on, etc.) rather than manually sequencing basic movements
2. For object manipulation: pick_up_object → move/place → done
3. For stacking: Use stack_objects or pick_up_object + place_object_on
4. For dropping into containers: Use drop_object_above
5. For buttons: Use press_button (complete sequence)
6. NEVER move directly to an object position - always move above first to avoid collisions
7. Use wait_for_motion_complete between dependent operations

PLANNING STRATEGY:
1. Analyze the task and identify all objects involved
2. Determine the sequence: What needs to move where?
3. Choose the highest-level tools that accomplish each step
4. Ensure proper ordering: pick before place, move above before descending

TASK TO COMPLETE:
\"\"\"{task_prompt}\"\"\"

REQUIRED OUTPUT FORMAT (STRICT JSON):
Return ONLY a valid JSON array with no extra text, comments, or explanations.
Each element must have this exact structure:
{{
    "tool": "<exact tool name from AVAILABLE TOOLS>",
    "parameters": {{
        "<param1>": <value1>,
        "<param2>": <value2>
    }}
}}

VALIDATION CHECKLIST:
✓ Using exact tool names from the list above
✓ All required parameters included
✓ Numeric values as numbers (not strings)
✓ No comments or trailing commas
✓ Valid JSON array structure
✓ Using composite tools instead of manual sequences
✓ Logical execution order

OUTPUT:
"""
    
    return prompt


# Example enhanced prompt for specific scenarios:

def create_scenario_specific_prompt(scenario_type: str, task_prompt: str, tools_json: str) -> str:
    """
    Create prompts optimized for specific scenario types
    """
    
    base_context = f"""
You are controlling a UR3 robotic arm. Available tools:
{tools_json}

TASK: {task_prompt}
"""
    
    if scenario_type == "pickup_and_place":
        specific_guidance = """
STRATEGY FOR PICKUP AND PLACE:
1. Use pick_up_object for the source object
2. Use place_object_on or drop_object_above for the destination
3. These composite tools handle all safety movements automatically

Example: "Move red cube to bowl"
[
    {{"tool": "pick_up_object", "parameters": {{"object_name": "red cube"}}}},
    {{"tool": "drop_object_above", "parameters": {{"target_object": "bowl", "drop_height": 10}}}}
]
"""
    
    elif scenario_type == "stacking":
        specific_guidance = """
STRATEGY FOR STACKING:
1. Stack from bottom to top
2. Use stack_objects tool which handles pickup and placement
3. Or use pick_up_object + place_object_on with appropriate z_offset

Example: "Stack red cube on blue cube"
[
    {{"tool": "stack_objects", "parameters": {{"object_to_stack": "red cube", "base_object": "blue cube"}}}}
]
"""
    
    elif scenario_type == "sandwich_making":
        specific_guidance = """
STRATEGY FOR SANDWICH/LAYERING:
1. Work from bottom layer to top: plate → bread → toppings → bread
2. Use place_object_on with z_offset to account for layer thickness
3. Layer items in logical order

Example sequence:
[
    {{"tool": "pick_up_object", "parameters": {{"object_name": "bread"}}}},
    {{"tool": "place_object_on", "parameters": {{"target_object": "plate", "z_offset": 2}}}},
    {{"tool": "pick_up_object", "parameters": {{"object_name": "lettuce"}}}},
    {{"tool": "place_object_on", "parameters": {{"target_object": "bread", "z_offset": 2}}}}
]
"""
    
    elif scenario_type == "button_press":
        specific_guidance = """
STRATEGY FOR BUTTON PRESSING:
1. Use press_button tool - it handles the complete sequence
2. No need to manually move or control gripper

Example:
[
    {{"tool": "press_button", "parameters": {{"button_name": "button"}}}}
]
"""
    
    else:
        specific_guidance = """
GENERAL STRATEGY:
1. Break task into clear sub-goals
2. Use highest-level tools available
3. Ensure logical sequencing
4. Consider object dimensions and collision avoidance
"""
    
    return base_context + specific_guidance + "\n\nOUTPUT (JSON array only):"


# Prompt engineering tips for different complexity levels:

COMPLEXITY_GUIDELINES = {
    "simple": {
        "description": "Single object, single action (e.g., pick up cube)",
        "approach": "Use one composite tool",
        "example_tools": ["pick_up_object", "press_button"]
    },
    
    "medium": {
        "description": "Multiple objects or multi-step (e.g., move A to B)",
        "approach": "Chain 2-3 composite tools",
        "example_tools": ["pick_up_object", "place_object_on"]
    },
    
    "complex": {
        "description": "Many objects, ordering matters (e.g., make sandwich)",
        "approach": "Sequence 5+ tools, pay attention to order and offsets",
        "example_tools": ["pick_up_object", "place_object_on (multiple times)"]
    },
    
    "advanced": {
        "description": "Precise positioning or conditional logic",
        "approach": "May need basic tools for fine control",
        "example_tools": ["move_above_object", "move_to_position", "move_relative"]
    }
}
