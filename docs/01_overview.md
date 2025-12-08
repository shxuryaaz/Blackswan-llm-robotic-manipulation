# 1. Overview

## Problem Statement

The Duality AI Hackathon – LLM Robotic Arm Challenge requires participants to control a UR3 robotic arm in FalconSim using a Large Language Model (LLM) to generate manipulation plans. The challenge is to create a robust system where:

- An LLM (Google Gemini) receives natural language task descriptions
- The LLM selects from a set of available tools (robot actions)
- The LLM outputs a JSON sequence of tool calls
- The robot executes these tool calls to complete the task

The system must be reliable, reproducible, and well-documented for judges to evaluate.

## Our Approach

### Toolkit Design
We designed a modular toolkit with clear separation of concerns:
- **Tool Definitions**: Centralized tool schemas with LLM-optimized descriptions
- **Controller Node**: ROS2 node for executing tool calls on the UR3 robot
- **Gemini Interface**: Clean abstraction for LLM communication
- **Safety Utilities**: Workspace constraints and validation

### Prompting Strategy
- Carefully crafted tool descriptions that guide the LLM's decision-making
- Task prompts that emphasize safety and sequential dependencies
- JSON-only output enforcement to ensure parseable responses

## High-Level Architecture

```
┌─────────────────┐
│  Task Prompt    │  (Natural language from prompts/)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Gemini LLM      │  (Receives task + tool definitions)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ JSON Tool Calls │  (Array of {tool, parameters})
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ UR3 Controller  │  (Executes tool calls sequentially)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  FalconSim      │  (Robot actions in simulation)
└─────────────────┘
```

### Component Breakdown

1. **defined_tools.py**: Defines tool schemas with natural language descriptions
2. **gemini_interface.py**: Builds prompts, calls Gemini API, parses responses
3. **ur3_controller_node.py**: ROS2 node that executes tool calls
4. **config.py**: Configuration and API key management
5. **safety_utils.py**: Workspace bounds and validation
6. **prompts/**: Task descriptions for each scenario

## Summary of Results

### Scenario 1: Move Red Cube to Bowl
- **Success Rate**: [To be filled after testing]
- **Key Observations**: [To be filled]

### Scenario 2: Sandwich Assembly
- **Success Rate**: [To be filled after testing]
- **Key Observations**: [To be filled]

### Scenario 3: Button and Stove Interaction
- **Success Rate**: [To be filled after testing]
- **Key Observations**: [To be filled]

### Overall Performance
- **Reliability**: [To be filled]
- **Reproducibility**: [To be filled]
- **Tool Call Efficiency**: [To be filled]

## Key Contributions

1. **Well-Structured Toolkit**: Modular design that separates tool definitions, execution, and LLM integration
2. **Safety-First Approach**: Built-in workspace validation and safety utilities
3. **Comprehensive Documentation**: Clear documentation for judges and reproducibility
4. **Robust Prompting**: Tool descriptions optimized for LLM understanding

## Next Steps

- Complete testing on Duality VM
- Refine tool descriptions based on initial results
- Optimize prompts for each scenario
- Document failures and fixes (see `05_failures_and_fixes.md`)

