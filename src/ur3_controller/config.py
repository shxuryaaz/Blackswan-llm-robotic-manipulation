"""
Configuration module for UR3 controller and Gemini integration.

This module handles:
    - Gemini API key retrieval from environment variables
    - Model selection (Gemini 2.5 vs 3.0)
    - Timeout and retry configuration
"""

import os
from typing import Optional


# Gemini Model Identifiers
GEMINI_MODEL_DEFAULT = "gemini-2.5-pro"
GEMINI_MODEL_COMPARISON = "gemini-3.0-pro"

# API Configuration
GEMINI_API_KEY_ENV_VAR = "GEMINI_API_KEY"

# Timeout and Retry Settings
DEFAULT_TIMEOUT_SECONDS = 30.0
DEFAULT_MAX_RETRIES = 3
DEFAULT_RETRY_DELAY_SECONDS = 1.0

# Tool Execution Settings
TOOL_EXECUTION_TIMEOUT_SECONDS = 10.0
MAX_TOOL_CALLS_PER_PLAN = 50


def get_gemini_api_key() -> str:
    """
    Retrieve the Gemini API key from environment variables.
    
    This function reads the GEMINI_API_KEY environment variable and raises
    a clear error if it's not set. This ensures we never hardcode API keys.
    
    Returns:
        str: The Gemini API key
        
    Raises:
        RuntimeError: If GEMINI_API_KEY is not set in the environment
        
    Example:
        >>> api_key = get_gemini_api_key()
        >>> # Use api_key to authenticate with Gemini API
    """
    api_key = os.getenv(GEMINI_API_KEY_ENV_VAR)
    
    if not api_key:
        raise RuntimeError(
            f"GEMINI_API_KEY environment variable is not set. "
            f"Please set it before running the system:\n"
            f"  export {GEMINI_API_KEY_ENV_VAR}=your-api-key-here"
        )
    
    if api_key.strip() == "":
        raise RuntimeError(
            f"GEMINI_API_KEY environment variable is set but empty. "
            f"Please provide a valid API key."
        )
    
    return api_key


def get_gemini_model(model_name: Optional[str] = None) -> str:
    """
    Get the Gemini model identifier to use.
    
    Args:
        model_name: Optional model name override. If None, returns default.
        
    Returns:
        str: Model identifier (e.g., "gemini-2.5-pro")
    """
    if model_name:
        return model_name
    return GEMINI_MODEL_DEFAULT

