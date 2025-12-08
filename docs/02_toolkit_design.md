# 2. Toolkit Design

## Design Goals

### Granularity vs. Abstraction
- **Balance**: Tools should be granular enough for precise control but abstract enough to reduce LLM complexity
- **Decision**: We chose 4 core tools that cover common manipulation patterns:
  - `move_to_position`: Direct coordinate control (for precise positioning)
  - `move_to_object`: Object-centric movement (for intuitive manipulation)
  - `move_above_object`: Safety-focused pre-positioning (for collision avoidance)
  - `set_gripper_state`: Gripper control (for grasping/releasing)

### Safety
- **Workspace Validation**: All positions are clamped to workspace bounds
- **Safety Utilities**: Built-in functions for position validation and height offsets
- **Tool Descriptions**: Natural language descriptions emphasize safety constraints

### Clarity for LLM
- **Detailed Descriptions**: Each tool has extensive natural language descriptions explaining:
  - When to use the tool
  - What assumptions it makes
  - Constraints and invariants
  - Example usage patterns
- **Parameter Schemas**: Clear JSON schemas with descriptions for each parameter

## Tool List

### 1. move_to_position
- **Purpose**: Direct movement to specific 3D coordinates
- **Use Case**: When exact coordinates are known or required
- **Parameters**: `x`, `y`, `z` (floats, in millimeters)
- **Notes**: Less intuitive for LLM, but necessary for precise control

### 2. move_to_object
- **Purpose**: Move end-effector to a pose near a target object
- **Use Case**: Primary tool for object interaction
- **Parameters**: `object_name` (string)
- **Notes**: Most intuitive for LLM, automatically calculates appropriate position

### 3. move_above_object
- **Purpose**: Position end-effector above an object at a safe height
- **Use Case**: Essential for collision avoidance before picking/placing
- **Parameters**: `object_name` (string), `height_offset` (float, optional, default 10.0mm)
- **Notes**: Critical safety tool, emphasized in all tool descriptions

### 4. set_gripper_state
- **Purpose**: Open or close the gripper
- **Use Case**: Grasping and releasing objects
- **Parameters**: `state` (enum: "open" | "close")
- **Notes**: Simple but critical for manipulation tasks

## Design Tradeoffs

### Why These Tools?

**Included:**
- `move_above_object`: Essential for safety, prevents collisions
- `move_to_object`: Most intuitive for LLM, reduces coordinate reasoning
- `set_gripper_state`: Necessary for grasping, simple interface
- `move_to_position`: Provides fallback for precise control

**Not Included (Potential Future Extensions):**
- `press_button`: Could be added for Scenario 3, but `move_to_position` may suffice
- `wait`: Not needed if execution is synchronous
- `get_object_pose`: LLM doesn't need explicit pose queries if tools handle it
- `check_gripper_state`: State can be inferred from tool call sequence

### Tool Description Quality

Each tool description includes:
1. **Primary Purpose**: What the tool does
2. **When to Use**: Guidance on appropriate usage
3. **Constraints**: Important limitations or requirements
4. **Sequential Patterns**: How it fits into common manipulation sequences

Example from `move_above_object`:
> "This tool is essential for safe manipulation: it positions the arm above an object before attempting to pick or place it, reducing collision risk."

### Parameter Design

- **Required vs. Optional**: Most parameters are required for clarity, except `height_offset` which has a sensible default
- **Type Safety**: All parameters have explicit types in JSON schema
- **Enums**: `set_gripper_state` uses enum to restrict values to "open" or "close"

## Implementation Notes

### Tool Execution Flow

1. LLM generates tool call: `{"tool": "move_to_object", "parameters": {"object_name": "red cube"}}`
2. `execute_tool_call` dispatches to appropriate method
3. Method validates parameters and applies safety checks
4. Method calls ROS2/FalconSim APIs (on VM)
5. Method logs execution and returns

### Safety Integration

- All position moves go through `clamp_position` to ensure workspace bounds
- Object names are validated against scene objects (when available)
- Height offsets default to safe values

## Future Enhancements

- **Tool Extensions**: Add scenario-specific tools if needed (e.g., `press_button`)
- **Dynamic Tool Loading**: Load tools from configuration files
- **Tool Validation**: Pre-validate tool calls before execution
- **Tool Chaining**: Optimize sequences of tool calls

