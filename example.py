"""
Example usage of the logging utility.
"""

from logger import Logger, LogLevel, debug, info, warning, error


def main():
    """Demonstrate the logging functionality."""
    
    # Using the default logger with convenience functions
    print("=== Using default logger ===")
    debug("This is a debug message")
    info("This is an info message")
    warning("This is a warning message")
    error("This is an error message")
    
    # Creating a custom logger
    print("\n=== Using custom logger ===")
    custom_logger = Logger(name="MyApp", level=LogLevel.DEBUG)
    custom_logger.debug("Debug message from custom logger")
    custom_logger.info("Info message from custom logger")
    custom_logger.warning("Warning message from custom logger")
    custom_logger.error("Error message from custom logger")
    
    # Changing log level
    print("\n=== After changing log level to WARNING ===")
    custom_logger.set_level(LogLevel.WARNING)
    custom_logger.debug("This debug message won't be shown")
    custom_logger.info("This info message won't be shown")
    custom_logger.warning("This warning message will be shown")
    custom_logger.error("This error message will be shown")


if __name__ == "__main__":
    main()
