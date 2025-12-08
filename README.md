# LLM-Controlled Robotic Manipulation System

**Duality AI Hackathon Submission** | UR3 Robotic Arm Control via Google Gemini

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Overview

This repository contains our submission for the **Duality AI Hackathon – LLM Robotic Arm Challenge**. We developed a production-quality ROS2-based system that enables Google Gemini to generate and execute manipulation plans for a UR3 robotic arm in FalconSim.

Our approach emphasizes:
- **Safety-first design** with workspace validation and collision avoidance
- **LLM-optimized tool design** that matches how language models reason about manipulation
- **Robust prompt engineering** for consistent, reliable tool call generation
- **Comprehensive documentation** for judge evaluation and reproducibility

## System Architecture

The system follows a clean three-layer architecture:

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
   - 4 core manipulation tools with LLM-optimized descriptions
   - Object-centric design for intuitive LLM reasoning

2. **LLM Integration Layer** (`gemini_interface.py`)
   - Prompt construction from task descriptions
   - JSON response parsing and validation
   - Error handling for malformed outputs

3. **Execution Layer** (`ur3_controller_node.py`)
   - ROS2 node for robot control
   - Safety validation at every step
   - State tracking and logging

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

**Note:** Full execution requires the Duality VM with ROS2 and FalconSim. The code structure is complete and ready for deployment.

## Project Structure

```
.
├── src/
│   └── ur3_controller/          # Core ROS2 package
│       ├── ur3_controller_node.py  # Robot controller (ROS2 node)
│       ├── defined_tools.py          # Tool schemas for LLM
│       ├── gemini_interface.py       # Gemini API integration
│       ├── config.py                 # Configuration management
│       └── utils/
│           ├── logging_utils.py      # Centralized logging
│           └── safety_utils.py       # Workspace validation
├── prompts/                      # Task prompts for scenarios
│   ├── SCENARIO_01_move_cube.md
│   ├── SCENARIO_02_sandwich_task.md
│   ├── SCENARIO_03_button_and_stove.md
│   └── BONUS_gemini2_vs_gemini3.md
├── docs/                         # Detailed documentation
│   ├── 01_overview.md
│   ├── 02_toolkit_design.md
│   ├── 03_prompting_strategy.md
│   ├── 04_scenarios_and_results.md
│   ├── 05_failures_and_fixes.md
│   └── 06_repro_instructions.md
├── tests/                        # Offline test suite
│   └── test_tools_offline.py
├── slides/                       # Presentation notes
│   └── SLIDE_NOTES_scenarios.md
├── technical_report.md           # Complete technical documentation
├── README.md                     # This file
├── LICENSE
└── pyproject.toml
```

## Tool Set

Our system provides 4 manipulation primitives optimized for LLM understanding:

| Tool | Purpose | Key Parameters |
|------|---------|----------------|
| `move_above_object` | Safe approach positioning | `obj_name`, `height` (default 15.0cm) |
| `grab_object` | Close gripper to grasp | `obj_name` |
| `place_on_target` | Open gripper to release | `target_name` |
| `safe_pick_and_place` | Complete manipulation sequence | `obj_name`, `target_name` |

**Design Philosophy:** We chose object-centric tools over coordinate-based control because LLMs reason better about objects than coordinates, reducing planning complexity while maintaining safety.

See `src/ur3_controller/defined_tools.py` for complete tool definitions and descriptions.

## Scenarios

The system handles three main manipulation scenarios:

1. **Scenario 1: Move Red Cube to Bowl**
   - Basic pick-and-place with collision avoidance
   - Tests safety patterns and precision

2. **Scenario 2: Sandwich Assembly**
   - Sequential manipulation with ordering constraints
   - Validates multi-step planning capabilities

3. **Scenario 3: Button and Stove Interaction**
   - Dependency understanding and spatial reasoning
   - Tests conditional execution patterns

See `prompts/` directory for detailed scenario descriptions and expected outputs.

## Key Features

### Safety-First Design
- Workspace boundary validation on all position moves
- State tracking prevents invalid operations
- Collision avoidance built into tool sequences

### LLM-Optimized Tools
- Object-centric design matches LLM reasoning patterns
- Clear, descriptive tool names and parameters
- Composite tools reduce planning complexity

### Robust Prompting
- Explicit safety instructions in every prompt
- JSON-only output enforcement
- Scenario-specific hints without giving away solutions

### Comprehensive Testing
- Offline test suite validates core functionality
- Parameter validation and error handling
- Safety utility function testing

## Configuration

### Gemini API Key

Set your API key as an environment variable:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

**Security:** Never commit API keys to the repository. The `.gitignore` file excludes credential files.

### Model Selection

Default model: `gemini-2.5-pro`  
Comparison model: `gemini-3.0-pro`

Configure in `src/ur3_controller/config.py` if needed.

## Testing

Run the offline test suite (no ROS2 or Gemini API required):

```bash
pytest tests/
```

Tests validate:
- Tool definition structure
- Parameter validation
- Safety utility functions
- Controller method execution

## Documentation

- **Technical Report** (`technical_report.md`): Complete design documentation, methodology, and analysis
- **Scenario Prompts** (`prompts/`): Task descriptions with expected outputs
- **Detailed Docs** (`docs/`): Architecture, design decisions, and troubleshooting

## Reproducibility

All code is version-controlled and thoroughly documented. The technical report includes:
- Complete architecture documentation
- Tool design rationale and tradeoffs
- Prompt engineering strategy
- Step-by-step judge execution instructions
- Failure analysis and fixes

## Development Notes

**VM Access Constraints:** Execution testing on the Duality VM could not be completed due to limited hackathon availability. Code, prompts, and engineering documentation are complete and follow official guidelines. Please execute validation using the provided scripts inside the FalconSim VM.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Repository

**GitHub:** [github.com/shxuryaaz/llm-robotic-manipulation](https://github.com/shxuryaaz/llm-robotic-manipulation)

---

**For detailed technical information, see [technical_report.md](technical_report.md)**
