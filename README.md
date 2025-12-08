# Duality AI – LLM Robotic Arm Control (UR3 + Gemini)

A production-quality toolkit for controlling a UR3 robotic arm in Duality's FalconSim using Google Gemini LLM to generate and execute manipulation plans.

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Note**: Execution testing on VM could not be completed due to VM access constraints during limited hackathon availability. Code, prompts, and engineering documentation are complete and follow official guidelines. Please execute validation using the provided scripts inside FalconSim VM.

---

## Challenge Context

This repository is our submission for the **Duality AI Hackathon – LLM Robotic Arm Challenge (P3)**.

### Objective

We are controlling a UR3 robotic arm in Duality's FalconSim simulation environment. An LLM (Google Gemini) is given:
- A natural language **TASK** describing a manipulation goal
- A set of **TOOLS** (name, schema, description) representing available robot actions

The LLM must output a JSON array of tool calls, which our code executes sequentially to complete the task.

### Judging Criteria

- **Task completion accuracy**: Success rate across multiple runs
- **Reliability / reproducibility**: Consistent performance (best-of-3 runs per scenario)
- **Clarity of documentation**: Well-structured code and documentation for judges

---

## High-Level Architecture

### Component Overview

- **`defined_tools.py`** → Defines tool schemas and natural language descriptions that the LLM sees
- **`ur3_controller_node.py`** → ROS2 node that calls UR3 SDK and FalconSim APIs to execute tool calls
- **`gemini_interface.py`** → Communicates with Google Gemini API, formats prompts, and parses tool call responses
- **`prompts/`** → Human-written task prompts for each hackathon scenario

### Data Flow

```
User Prompt → Gemini LLM → JSON Tool Calls → UR3 Controller Node → FalconSim
```

1. A scenario provides a **task prompt** (natural language)
2. **Gemini** receives the task + tool definitions (JSON schema)
3. **Gemini** returns a JSON array of tool calls: `[{"tool": "move_to_object", "parameters": {...}}, ...]`
4. **UR3 Controller** executes each tool call sequentially
5. Actions are performed in **FalconSim** via ROS2 interfaces

---

## Setup Instructions

### Local Development (Repository Setup)

This repository mirrors the `ur3_controller` package for submission and documentation. The actual ROS2 integration runs on the Duality VM.

#### 1. Clone Repository

```bash
git clone <repository-url>
cd duality-llm-robotic-arm
```

#### 2. Create Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

#### 3. Install Dependencies

```bash
pip install -e .
# Or for development dependencies:
pip install -e ".[dev]"
```

**Note**: ROS2 and FalconSim integration is done on the Duality VM; this repo mirrors the `ur3_controller` package for submission and documentation.

---

### Duality VM + FalconSim Setup

#### Judge Run Instructions

```bash
cd /home/ubuntu/ros2_ws
colcon build
source install/setup.bash
run_ur3
```

#### Development Setup

1. SSH into the Duality VM
2. Navigate to `/home/ubuntu/ros2_ws/src/ur3_controller/ur3_controller`
3. Copy code from this repo into the VM package directory
4. Source ROS2 workspace: `source /opt/ros/humble/setup.bash && source install/setup.bash`
5. Run `run_ur3` to start a scenario
6. Monitor logs and execution

---

## Gemini API Configuration

### Setting Up API Key

**CRITICAL**: Never commit your Gemini API key to GitHub.

1. Obtain a Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

2. Set it as an environment variable:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

3. The code reads the key via `config.get_gemini_api_key()`, which reads from the `GEMINI_API_KEY` environment variable.

4. For the Duality VM, add the export to your `~/.bashrc` or set it in the session before running scenarios.

**⚠️ WARNING**: The API key MUST NOT be pushed to GitHub. The `.gitignore` file excludes `.env` files and any files containing `GEMINI_API_KEY`.

---

## Running the System

### Entry Point

On the Duality VM, the main entry point is typically `run_ur3` (or a similar script provided by Duality). This script:
- Initializes the ROS2 node
- Loads scenario configuration
- Invokes the LLM with the task prompt
- Executes the returned tool calls

### Execution Flow

1. **Scenario defines a TASK string** (from `prompts/SCENARIO_*.md`)
2. **TOOLS are passed to Gemini** via JSON schema (from `defined_tools.py`)
3. **Gemini returns a sequence of tool calls** as a JSON array
4. **UR3 executes them** sequentially via `ur3_controller_node.py`

### Example Workflow

```python
# Conceptual flow (actual implementation on VM)
task = "Move the red cube to the bowl without pushing it."
tools = get_defined_tools()
plan = call_gemini_for_plan(task, tools)
execute_plan(plan)
```

---

## Project Structure

```
.
├── src/
│   └── ur3_controller/          # Core toolkit + ROS2 node logic
│       ├── __init__.py
│       ├── ur3_controller_node.py  # ROS2 node, tool execution
│       ├── defined_tools.py          # Tool schemas for LLM
│       ├── gemini_interface.py       # Gemini API integration
│       ├── config.py                 # Configuration & API key handling
│       └── utils/
│           ├── logging_utils.py      # Logging setup
│           └── safety_utils.py       # Safety checks & workspace limits
├── prompts/                      # Task prompts for each scenario
│   ├── SCENARIO_01_move_cube.md
│   ├── SCENARIO_02_sandwich_task.md
│   ├── SCENARIO_03_button_and_stove.md
│   └── BONUS_gemini2_vs_gemini3.md
├── docs/                         # Report content for judges (8-page PDF)
│   ├── 01_overview.md
│   ├── 02_toolkit_design.md
│   ├── 03_prompting_strategy.md
│   ├── 04_scenarios_and_results.md
│   ├── 05_failures_and_fixes.md
│   └── 06_repro_instructions.md
├── slides/                       # Notes for presentation slides
│   └── SLIDE_NOTES_scenarios.md
├── tests/                        # Offline tests (no ROS2, no Gemini)
│   ├── __init__.py
│   └── test_tools_offline.py
├── .gitignore
├── README.md
├── LICENSE
└── pyproject.toml
```

---

## Scenarios Overview

### Scenario 1: Move Red Cube to Bowl
- **Intent**: Move a red cube to a bowl without pushing or knocking it over
- **Success Criteria**: Cube is placed inside the bowl, no collisions, stable final state
- **Key Challenges**: Precise positioning, using `move_above_object` to avoid collisions

### Scenario 2: Sandwich Assembly
- **Intent**: Stack ingredients (bread, lettuce, tomato, cheese, turkey) in correct order on a plate
- **Success Criteria**: All ingredients stacked in proper sequence, stable assembly
- **Key Challenges**: Sequential manipulation, maintaining stack stability

### Scenario 3: Button and Stove Interaction
- **Intent**: Press a button to activate a mechanism, then move an object to the stove area
- **Success Criteria**: Button pressed successfully, object positioned correctly on stove
- **Key Challenges**: Sequential actions with dependencies, spatial reasoning

### Bonus: Gemini 2.5 vs 3.0 Comparison
- **Intent**: Compare performance, reliability, and tool call efficiency between Gemini 2.5 Pro and Gemini 3.0 Pro
- **Success Criteria**: Quantitative metrics (success rate, tool call count, execution time)
- **Key Challenges**: Fair comparison methodology, consistent test conditions

---

## Reproducibility Notes (for Judges)

### Setup Checklist

- [ ] Clone this repository
- [ ] Set up Python 3.10+ virtual environment
- [ ] Install dependencies: `pip install -e .`
- [ ] Set `GEMINI_API_KEY` environment variable
- [ ] (On Duality VM) Copy code to `/home/ubuntu/ros2_ws/src/ur3_controller/ur3_controller`
- [ ] Source ROS2 workspace on VM
- [ ] Verify FalconSim is running and accessible

### Running Scenarios

1. Navigate to the scenario prompt file in `prompts/`
2. Use the task description as input to the system
3. Run the scenario using the VM's execution script
4. Monitor logs for tool calls and execution status
5. Verify success criteria are met

### Interpreting Results

- **Logs**: Check `ur3_controller_node.py` logs for tool execution sequence
- **Gemini Output**: Review the JSON tool call array returned by Gemini
- **Success Metrics**: Compare final state against scenario success criteria
- **Reproducibility**: Run each scenario 3+ times and record success rate

### Modifying Prompts or Tools

- **Prompts**: Edit files in `prompts/` directory
- **Tools**: Modify `defined_tools.py` to add/change tool definitions
- **Safety**: Update `safety_utils.py` for workspace limits or constraints
- **Configuration**: Adjust `config.py` for model selection or timeouts

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Acknowledgments

- Duality AI for providing the hackathon platform and FalconSim environment
- Google for Gemini LLM API
- Universal Robots for UR3 SDK and documentation

