# 6. Reproducibility Instructions

## For Judges: Step-by-Step Setup

### Prerequisites
- Access to Duality VM with ROS2 and FalconSim
- Python 3.10+ installed
- Gemini API key from Google AI Studio

### Step 1: Clone Repository
```bash
git clone <repository-url>
cd duality-llm-robotic-arm
```

### Step 2: Set Up Python Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### Step 3: Configure Gemini API Key
```bash
export GEMINI_API_KEY="your-api-key-here"
```

**⚠️ IMPORTANT**: Never commit the API key to the repository.

### Step 4: Copy Code to Duality VM
```bash
# On your local machine, copy the ur3_controller package to VM
scp -r src/ur3_controller/ user@duality-vm:/home/ubuntu/ros2_ws/src/ur3_controller/ur3_controller/
```

### Step 5: Set Up on Duality VM
```bash
# SSH into VM
ssh user@duality-vm

# Navigate to workspace
cd /home/ubuntu/ros2_ws/src/ur3_controller/ur3_controller

# Set API key (add to ~/.bashrc for persistence)
export GEMINI_API_KEY="your-api-key-here"

# Source ROS2 workspace
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
```

### Step 6: Verify Installation
```bash
# Check that Python can import the package
python3 -c "from ur3_controller.defined_tools import get_defined_tools; print(len(get_defined_tools()))"
```

---

## Running Each Scenario

### Scenario 1: Move Red Cube to Bowl

1. **Load Scenario**: Use `run_ur3` with scenario 1 configuration
2. **Monitor Execution**: Watch logs for tool call sequence
3. **Verify Success**: Check that cube is in bowl, no collisions
4. **Record Results**: Document success/failure, tool call sequence

### Scenario 2: Sandwich Assembly

1. **Load Scenario**: Use `run_ur3` with scenario 2 configuration
2. **Monitor Execution**: Watch logs for tool call sequence
3. **Verify Success**: Check ingredient order and stack stability
4. **Record Results**: Document success/failure, tool call sequence

### Scenario 3: Button and Stove Interaction

1. **Load Scenario**: Use `run_ur3` with scenario 3 configuration
2. **Monitor Execution**: Watch logs for tool call sequence
3. **Verify Success**: Check button pressed, object on stove
4. **Record Results**: Document success/failure, tool call sequence

---

## Changing Prompts or Tools

### Modifying Prompts

1. Edit scenario prompt files in `prompts/SCENARIO_*.md`
2. Update task description as needed
3. Re-run scenario to test changes

### Modifying Tools

1. Edit `src/ur3_controller/defined_tools.py`
2. Update tool descriptions or add new tools
3. Update `ur3_controller_node.py` to implement new tool execution
4. Re-run scenarios to test changes

### Modifying Safety Constraints

1. Edit `src/ur3_controller/utils/safety_utils.py`
2. Update workspace bounds or validation logic
3. Re-run scenarios to verify safety still works

---

## Interpreting Logs and Outputs

### Log Format
```
YYYY-MM-DD HH:MM:SS - ur3_controller.gemini_interface - INFO - Calling Gemini to generate plan
YYYY-MM-DD HH:MM:SS - ur3_controller.ur3_controller_node - INFO - Executing tool call: move_to_object
```

### Key Log Messages
- **"Calling Gemini to generate plan"**: LLM is being invoked
- **"Plan generated: N tool calls"**: LLM returned a plan
- **"Executing tool call: [tool_name]"**: Robot is executing an action
- **"Tool call completed: [tool_name]"**: Action finished successfully
- **"Error executing tool call"**: Something went wrong

### Tool Call Sequence
The logs show the sequence of tool calls in order. Compare this to the expected sequence in the scenario prompt.

### Success Indicators
- All tool calls complete without errors
- Final state matches scenario success criteria
- No collision warnings in logs

---

## Troubleshooting

### Issue: "GEMINI_API_KEY environment variable is not set"
**Solution**: Set the environment variable:
```bash
export GEMINI_API_KEY="your-key"
```

### Issue: "Tool '[name]' not found"
**Solution**: Check that tool is defined in `defined_tools.py` and implemented in `ur3_controller_node.py`

### Issue: "Invalid JSON in Gemini response"
**Solution**: Check prompt format, ensure JSON-only output instruction is clear

### Issue: "Object '[name]' not found in scene"
**Solution**: Verify object names match scene objects, check tool call parameters

### Issue: ROS2 node not starting
**Solution**: Verify ROS2 workspace is sourced, check node implementation

---

## Best Practices for Reproducibility

1. **Document Everything**: Record exact commands, API versions, environment setup
2. **Version Control**: Commit all code changes, tag releases
3. **Consistent Environment**: Use same Python version, ROS2 version, Gemini model
4. **Multiple Runs**: Run each scenario multiple times to assess reliability
5. **Log Everything**: Save logs from each run for analysis

---

## Contact and Support

For questions or issues:
- Check documentation in `docs/` directory
- Review code comments in source files
- Consult Duality AI hackathon documentation

---

## Appendix: Environment Details

### Python Version
- **Required**: Python 3.10+
- **Tested On**: [To be filled]

### ROS2 Version
- **Required**: ROS2 Humble (or as specified by Duality)
- **Tested On**: [To be filled]

### Gemini API
- **Model**: Gemini 2.5 Pro (default) or Gemini 3.0 Pro (for comparison)
- **API Version**: [To be filled]

### Dependencies
See `pyproject.toml` for Python dependencies. ROS2 dependencies are installed separately on the VM.

