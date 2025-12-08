# LLM-Controlled Robotic Manipulation System

**Duality AI Hackathon Submission - UR3 Robotic Arm Control via Google Gemini**

This repository contains our submission for the Duality AI Hackathon LLM Robotic Arm Challenge. We developed a ROS2-based system that enables Google Gemini to generate and execute manipulation plans for a UR3 robotic arm in FalconSim.

## Quick Start

### For Judges

```bash
cd /home/ubuntu/ros2_ws
colcon build
source install/setup.bash
export GEMINI_API_KEY="your-api-key"
run_ur3
```

### Local Setup

```bash
git clone https://github.com/shxuryaaz/llm-robotic-manipulation.git
cd llm-robotic-manipulation
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

**Note:** Full execution requires the Duality VM with ROS2 and FalconSim. See `technical_report.md` for complete details.

## Project Structure

```
.
├── src/ur3_controller/          # Core ROS2 package
│   ├── ur3_controller_node.py  # Robot controller implementation
│   ├── defined_tools.py        # Tool schemas for LLM
│   ├── gemini_interface.py     # Gemini API integration
│   ├── config.py               # Configuration management
│   └── utils/                  # Safety and logging utilities
├── prompts/                    # Task prompts for scenarios
│   ├── SCENARIO_01_move_cube.md
│   ├── SCENARIO_02_sandwich_task.md
│   ├── SCENARIO_03_button_and_stove.md
│   └── BONUS_gemini2_vs_gemini3.md
├── docs/                       # Detailed documentation
├── tests/                      # Offline test suite
├── technical_report.md         # Complete technical documentation
└── README.md                   # This file
```

## System Overview

The system follows a three-layer architecture:

1. **Tool Definition Layer**: 4 core manipulation tools optimized for LLM understanding
2. **LLM Integration Layer**: Prompt construction and JSON response parsing
3. **Execution Layer**: ROS2 node with safety validation

**Data Flow:**
```
Task Prompt → Gemini LLM → JSON Tool Calls → UR3 Controller → FalconSim
```

## Key Features

- **Safety-First Design**: Workspace validation and collision avoidance built into every tool
- **LLM-Optimized Tools**: Object-centric tools that match how language models reason
- **Robust Prompting**: Carefully engineered prompts for consistent tool call generation
- **Comprehensive Testing**: Offline test suite validates core functionality

## Tool Set

Our system provides 4 manipulation primitives:

- `move_above_object` - Safe approach positioning
- `grab_object` - Gripper control for grasping
- `place_on_target` - Object release at target location
- `safe_pick_and_place` - Complete manipulation sequence

See `src/ur3_controller/defined_tools.py` for complete tool definitions.

## Documentation

- **Technical Report**: See `technical_report.md` for complete design documentation, methodology, and analysis
- **Scenario Prompts**: Task descriptions in `prompts/`
- **Detailed Docs**: Additional documentation in `docs/`

## Configuration

Set your Gemini API key as an environment variable:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

**Important:** Never commit API keys to the repository.

## Testing

Run offline tests (no ROS2 or Gemini required):

```bash
pytest tests/
```

## Scenarios

The system handles three main scenarios:

1. **Move Red Cube to Bowl** - Basic pick-and-place with collision avoidance
2. **Sandwich Assembly** - Sequential manipulation with ordering constraints
3. **Button and Stove** - Dependency understanding and spatial reasoning

## Reproducibility

All code is version-controlled and documented. The technical report includes:
- Complete architecture documentation
- Tool design rationale
- Prompt engineering strategy
- Judge execution instructions

## License

MIT License - see `LICENSE` file for details.

## Contact

For questions about this submission, refer to the technical report or repository documentation.

---

**Repository**: [github.com/shxuryaaz/llm-robotic-manipulation](https://github.com/shxuryaaz/llm-robotic-manipulation)
