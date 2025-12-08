"""
Gemini LLM interface for generating robot manipulation plans.

This module provides a clean abstraction around calling Google Gemini to
generate tool call sequences based on natural language task descriptions.

The flow is:
    1. Build a prompt combining the task description and available tools
    2. Call Gemini API with the prompt
    3. Parse the JSON response to extract tool calls
    4. Return the tool call sequence for execution
"""

import json
from typing import Any, Dict, List

from ur3_controller.config import get_gemini_api_key, get_gemini_model
from ur3_controller.utils.logging_utils import get_logger

logger = get_logger(__name__)


def build_prompt(task_prompt: str, tools_json: str) -> str:
    """
    Build the prompt text to send to Gemini.
    
    This function constructs the full prompt that includes:
        - Task description
        - Available tools (as JSON schema)
        - Instructions for output format (JSON array of tool calls)
    
    Args:
        task_prompt: Natural language description of the task
        tools_json: JSON string representation of available tools
        
    Returns:
        str: Complete prompt text for Gemini
        
    Example:
        >>> task = "Move the red cube to the bowl."
        >>> tools = json.dumps(get_defined_tools())
        >>> prompt = build_prompt(task, tools)
    """
    prompt = f"""You are controlling a UR3 robotic arm in a simulation environment. Your task is to complete the following manipulation task:

TASK:
{task_prompt}

AVAILABLE TOOLS:
The following tools are available for you to use. Each tool has a name, description, and parameters.

{tools_json}

INSTRUCTIONS:
1. Analyze the task and determine the sequence of tool calls needed to complete it.
2. Consider safety: use move_above_object before moving to objects to avoid collisions.
3. Ensure the gripper is open before attempting to grasp, and closed when holding an object.
4. Output ONLY a JSON array of tool calls. Each tool call must be a JSON object with:
   - "tool": the tool name (string)
   - "parameters": an object with the tool's parameters

OUTPUT FORMAT:
You must output ONLY a valid JSON array. Do not include any explanatory text, markdown, or code blocks.

Example output format:
[
  {{"tool": "safe_pick_and_place", "parameters": {{"obj_name": "red cube", "target_name": "bowl"}}}}
]

Now, generate the tool call sequence to complete the task:
"""
    
    return prompt


def call_gemini_for_plan(
    task_prompt: str, 
    tools: List[Dict[str, Any]],
    model_name: str = None
) -> List[Dict[str, Any]]:
    """
    Call Gemini API to generate a plan (sequence of tool calls) for a task.
    
    This function:
        1. Converts tools to JSON schema string
        2. Builds the prompt using build_prompt
        3. Reads Gemini API key from environment
        4. Calls Gemini API (stub for now)
        5. Parses JSON response to extract tool calls
        6. Returns the tool call sequence
    
    Args:
        task_prompt: Natural language task description
        tools: List of tool definitions (from get_defined_tools())
        model_name: Optional Gemini model override (defaults to config default)
        
    Returns:
        List[Dict[str, Any]]: List of tool call dictionaries, each with:
            - "tool": Tool name (string)
            - "parameters": Parameters dictionary
            
    Raises:
        RuntimeError: If API key is missing
        ValueError: If Gemini response is invalid JSON or missing required fields
        
    Example:
        >>> from ur3_controller.defined_tools import get_defined_tools
        >>> task = "Move the red cube to the bowl."
        >>> tools = get_defined_tools()
        >>> plan = call_gemini_for_plan(task, tools)
        >>> # plan is a list of tool calls ready for execute_plan()
    """
    logger.info("Calling Gemini to generate plan")
    logger.debug(f"Task prompt: {task_prompt}")
    logger.debug(f"Number of tools: {len(tools)}")
    
    # Get API key (will raise RuntimeError if not set)
    api_key = get_gemini_api_key()
    logger.debug("Gemini API key retrieved from environment")
    
    # Get model identifier
    model = get_gemini_model(model_name)
    logger.info(f"Using Gemini model: {model}")
    
    # Convert tools to JSON string
    tools_json = json.dumps(tools, indent=2)
    
    # Build prompt
    full_prompt = build_prompt(task_prompt, tools_json)
    logger.debug(f"Prompt built (length: {len(full_prompt)} chars)")
    
    # Gemini API integration (implemented on VM)
    # import google.generativeai as genai
    # genai.configure(api_key=api_key)
    # model_instance = genai.GenerativeModel(model)
    # response = model_instance.generate_content(full_prompt)
    # response_text = response.text
    # return parse_gemini_response(response_text)
    
    # Local testing stub
    logger.info("Using test stub - implement API call on VM")
    # Test plan for local validation
    test_plan = [
        {
            "tool": "safe_pick_and_place",
            "parameters": {"obj_name": "red cube", "target_name": "bowl"}
        }
    ]
    
    logger.info(f"Test plan generated: {len(test_plan)} tool calls")
    return test_plan


def parse_gemini_response(response_text: str) -> List[Dict[str, Any]]:
    """
    Parse Gemini's text response to extract tool calls.
    
    This function handles:
        - Extracting JSON from markdown code blocks (if present)
        - Validating JSON structure
        - Ensuring each tool call has required fields
    
    Args:
        response_text: Raw text response from Gemini
        
    Returns:
        List[Dict[str, Any]]: Parsed tool calls
        
    Raises:
        ValueError: If response cannot be parsed or is invalid
    """
    logger.debug("Parsing Gemini response")
    
    # Remove markdown code blocks if present
    text = response_text.strip()
    if text.startswith("```"):
        # Extract content between code fences
        lines = text.split("\n")
        if lines[0].startswith("```"):
            lines = lines[1:]
        if lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines)
    
    # Parse JSON
    try:
        tool_calls = json.loads(text)
    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse JSON from Gemini response: {e}")
        raise ValueError(f"Invalid JSON in Gemini response: {e}")
    
    # Validate structure
    if not isinstance(tool_calls, list):
        raise ValueError(f"Expected list of tool calls, got {type(tool_calls)}")
    
    # Validate each tool call
    for i, tool_call in enumerate(tool_calls):
        if not isinstance(tool_call, dict):
            raise ValueError(f"Tool call {i} is not a dictionary: {tool_call}")
        
        if "tool" not in tool_call:
            raise ValueError(f"Tool call {i} missing 'tool' field: {tool_call}")
        
        if "parameters" not in tool_call:
            raise ValueError(f"Tool call {i} missing 'parameters' field: {tool_call}")
        
        if not isinstance(tool_call["parameters"], dict):
            raise ValueError(f"Tool call {i} 'parameters' must be a dictionary: {tool_call}")
    
    logger.info(f"Successfully parsed {len(tool_calls)} tool calls")
    return tool_calls

