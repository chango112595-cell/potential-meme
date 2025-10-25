"""
Simple logging utility module.

This module provides basic logging functionality with different log levels.
"""

import sys
from datetime import datetime
from enum import Enum


class LogLevel(Enum):
    """Enumeration of log levels."""
    DEBUG = 0
    INFO = 1
    WARNING = 2
    ERROR = 3


class Logger:
    """A simple logger class for outputting messages with different severity levels."""
    
    def __init__(self, name="Logger", level=LogLevel.INFO):
        """
        Initialize the logger.
        
        Args:
            name: Name of the logger
            level: Minimum log level to display
        """
        self.name = name
        self.level = level
    
    def _log(self, level, message):
        """Internal method to format and output log messages."""
        if level.value >= self.level.value:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"[{timestamp}] [{self.name}] {level.name}: {message}", file=sys.stderr)
    
    def debug(self, message):
        """Log a debug message."""
        self._log(LogLevel.DEBUG, message)
    
    def info(self, message):
        """Log an info message."""
        self._log(LogLevel.INFO, message)
    
    def warning(self, message):
        """Log a warning message."""
        self._log(LogLevel.WARNING, message)
    
    def error(self, message):
        """Log an error message."""
        self._log(LogLevel.ERROR, message)
    
    def set_level(self, level):
        """Set the minimum log level."""
        self.level = level


# Create a default logger instance
default_logger = Logger()

# Convenience functions
def debug(message):
    """Log a debug message using the default logger."""
    default_logger.debug(message)


def info(message):
    """Log an info message using the default logger."""
    default_logger.info(message)


def warning(message):
    """Log a warning message using the default logger."""
    default_logger.warning(message)


def error(message):
    """Log an error message using the default logger."""
    default_logger.error(message)
