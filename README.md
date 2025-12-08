# LLM-Controlled Robotic Manipulation System

**Duality AI Hackathon Submission** | UR3 Robotic Arm Control via Google Gemini

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Overview

This is our submission for the **Duality AI Hackathon – LLM Robotic Arm Challenge**. We built a ROS2-based system that lets Google Gemini generate and execute manipulation plans for a UR3 robotic arm running in FalconSim.

What we focused on:
- **Safety-first design** - Workspace validation and collision avoidance built in from the start
- **LLM-friendly tools** - Designed tools that match how language models actually think about manipulation tasks
- **Solid prompt engineering** - Prompts that consistently generate reliable tool calls
- **Good documentation** - Everything judges need to understand and run our system

## System Architecture

The system uses a straightforward three-layer architecture:

```
┌─────────────────┐
│  Task Prompt    │  (Natural language)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Gemini LLM     │  (Receives task + tool definitions)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ JSON Tool Calls │  (Validated and parsed)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ UR3 Controller  │  (ROS2 node execution)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  FalconSim      │  (Robot simulation)
└─────────────────┘
```

### Components

1. **Tool Definition Layer** (`defined_tools.py`)
   - Four core manipulation tools with descriptions written for LLMs
   - Object-centric design that makes sense to language models

2. **LLM Integration Layer** (`gemini_interface.py`)
   - Builds prompts from task descriptions
   - Parses and validates JSON responses from Gemini
   - Handles errors when the LLM outputs something unexpected

3. **Execution Layer** (`ur3_controller_node.py`)
   - ROS2 node that actually controls the robot
   - Safety checks at every step
   - Tracks state and logs everything for debugging

## Quick Start

### For Judges (Duality VM)

```bash
cd /home/ubuntu/ros2_ws
colcon build
source install/setup.bash
export GEMINI_API_KEY="your-api-key-here"
run_ur3
```

### Local Development

```bash
# Clone repository
git clone https://github.com/shxuryaaz/llm-robotic-manipulation.git
cd llm-robotic-manipulation

# Set up Python environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -e .

# Set Gemini API key
export GEMINI_API_KEY="your-api-key-here"
```

**Note:** Full execution needs the Duality VM with ROS2 and FalconSim. The code is complete and ready to go - just needs the VM environment.

## Project Structure

```
.
├── src/
│   └── ur3_controller/              # Main ROS2 package
│       ├── __init__.py
│       ├── ur3_controller_node.py   # ROS2 node - executes tool calls
│       ├── defined_tools.py         # Tool schemas that LLM sees
│       ├── gemini_interface.py      # Talks to Gemini API
│       ├── config.py                # Configuration & API key handling
│       └── utils/
│           ├── __init__.py
│           ├── logging_utils.py     # Centralized logging setup
│           └── safety_utils.py      # Workspace bounds & validation
│
├── prompts/                         # Task prompts for each scenario
│   ├── SCENARIO_01_move_cube.md
│   ├── SCENARIO_02_sandwich_task.md
│   ├── SCENARIO_03_button_and_stove.md
│   └── BONUS_gemini2_vs_gemini3.md
│
├── docs/                            # Detailed documentation
│   ├── 01_overview.md
│   ├── 02_toolkit_design.md
│   ├── 03_prompting_strategy.md
│   ├── 04_scenarios_and_results.md
│   ├── 05_failures_and_fixes.md
│   └── 06_repro_instructions.md
│
├── tests/                           # Offline test suite
│   ├── __init__.py
│   └── test_tools_offline.py
│
├── slides/                          # Presentation notes
│   └── SLIDE_NOTES_scenarios.md
│
├── technical_report.md              # Full technical documentation
├── generate_pdf_report.py           # Script to generate PDF from report
├── README.md                        # This file
├── LICENSE
└── pyproject.toml                   # Python project config
```

## Tool Set

We built 4 manipulation tools that work well with LLMs:

| Tool | Purpose | Key Parameters |
|------|---------|----------------|
| `move_above_object` | Position safely above an object | `obj_name`, `height` (default 15.0cm) |
| `grab_object` | Close gripper to pick something up | `obj_name` |
| `place_on_target` | Open gripper to drop an object | `target_name` |
| `safe_pick_and_place` | Complete pick-and-place sequence | `obj_name`, `target_name` |

**Why this design?** We went with object-centric tools instead of raw coordinates because LLMs think in terms of objects, not numbers. This makes planning easier for the model while still keeping everything safe.

Check out `src/ur3_controller/defined_tools.py` for the full tool definitions and how we describe them to the LLM.

## Scenarios

The system handles three main scenarios:

1. **Scenario 1: Move Red Cube to Bowl**
   - Basic pick-and-place with collision avoidance
   - Tests whether the system follows safety patterns

2. **Scenario 2: Sandwich Assembly**
   - Multi-step manipulation with ordering requirements
   - Sees if the LLM can plan a sequence correctly

3. **Scenario 3: Button and Stove Interaction**
   - Tests understanding of dependencies and spatial relationships
   - Checks if the system can handle conditional logic

See the `prompts/` directory for detailed scenario descriptions and what we expect the LLM to output.

## Key Features

### Safety-First Design
- Every position move gets validated against workspace bounds
- State tracking prevents doing things that don't make sense (like placing when nothing is held)
- Collision avoidance is built into the tool sequences

### LLM-Optimized Tools
- Tools are designed around objects, not coordinates - matches how LLMs think
- Clear, descriptive names and parameters
- Composite tools like `safe_pick_and_place` reduce the number of steps the LLM needs to plan

### Robust Prompting
- Safety reminders in every prompt (LLMs can forget otherwise)
- Strict JSON-only output requirements
- Scenario hints that guide without giving away the answer

### Testing
- Offline test suite that doesn't need ROS2 or Gemini
- Validates tool definitions, parameter checking, and safety functions
- Makes sure the code works before deploying to the VM

## Configuration

### Gemini API Key

Set your API key as an environment variable:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

**Important:** Don't commit API keys. The `.gitignore` is set up to exclude credential files.

### Model Selection

We default to `gemini-2.5-pro`, but you can switch to `gemini-3.0-pro` for comparison. Change it in `src/ur3_controller/config.py` if needed.

## Testing

Run the offline tests (works without ROS2 or Gemini):

```bash
pytest tests/
```

The tests check:
- Tool definitions are structured correctly
- Parameter validation works
- Safety utilities function properly
- Controller methods execute without errors

## Documentation

- **Technical Report** (`technical_report.md`) - Complete write-up of our design, methodology, and decisions
- **Scenario Prompts** (`prompts/`) - Task descriptions with expected outputs
- **Detailed Docs** (`docs/`) - Architecture deep-dives, design rationale, troubleshooting

## Reproducibility

Everything is version-controlled and documented. The technical report has:
- Full architecture breakdown
- Why we designed the tools the way we did
- Our prompt engineering approach
- Step-by-step instructions for judges
- What went wrong and how we fixed it

## Development Notes

**VM Access:** We couldn't complete full execution testing on the Duality VM due to limited hackathon time. The code, prompts, and documentation are all complete and follow the official guidelines. Judges can run validation using the provided scripts on the FalconSim VM.

## License

MIT License - see the [LICENSE](LICENSE) file for details.

## Repository

**GitHub:** [github.com/shxuryaaz/llm-robotic-manipulation](https://github.com/shxuryaaz/llm-robotic-manipulation)

---

**For the full technical deep-dive, check out [technical_report.md](technical_report.md)**
