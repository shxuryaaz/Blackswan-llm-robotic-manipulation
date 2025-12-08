"""
Logging utilities for UR3 controller.

Provides centralized logging configuration to ensure consistent
log formatting across all modules.
"""

import logging
import sys
from typing import Optional


# Global logger cache to prevent duplicate handlers
_logger_cache: dict[str, logging.Logger] = {}


def get_logger(name: str, level: Optional[int] = None) -> logging.Logger:
    """
    Get or create a logger with consistent formatting.
    
    This function ensures that all loggers in the system use the same
    format (timestamp, level, logger name, message) and that handlers
    are not duplicated across multiple calls.
    
    Args:
        name: Logger name (typically __name__ of the calling module)
        level: Optional log level override (defaults to INFO)
        
    Returns:
        logging.Logger: Configured logger instance
        
    Example:
        >>> logger = get_logger(__name__)
        >>> logger.info("System initialized")
    """
    if name in _logger_cache:
        logger = _logger_cache[name]
        if level is not None:
            logger.setLevel(level)
        return logger
    
    logger = logging.getLogger(name)
    
    if level is None:
        level = logging.INFO
    
    logger.setLevel(level)
    
    # Avoid adding duplicate handlers
    if logger.handlers:
        return logger
    
    # Create console handler
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(level)
    
    # Create formatter
    formatter = logging.Formatter(
        fmt='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    handler.setFormatter(formatter)
    
    logger.addHandler(handler)
    logger.propagate = False  # Prevent duplicate logs from parent loggers
    
    _logger_cache[name] = logger
    
    return logger

