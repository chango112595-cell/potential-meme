# potential-meme

A simple logging utility for Python applications.

## Features

- Multiple log levels (DEBUG, INFO, WARNING, ERROR)
- Customizable logger instances
- Timestamp and logger name in output
- Easy-to-use convenience functions
- Configurable minimum log level

## Installation

No external dependencies required. Just copy `logger.py` to your project.

## Usage

### Basic Usage (Convenience Functions)

```python
from logger import debug, info, warning, error

debug("This is a debug message")
info("This is an info message")
warning("This is a warning message")
error("This is an error message")
```

### Custom Logger

```python
from logger import Logger, LogLevel

# Create a custom logger with a specific name and log level
logger = Logger(name="MyApp", level=LogLevel.DEBUG)

logger.debug("Debug message")
logger.info("Info message")
logger.warning("Warning message")
logger.error("Error message")

# Change log level dynamically
logger.set_level(LogLevel.WARNING)
```

## Example

Run the example file to see the logger in action:

```bash
python example.py
```

## Testing

Run the unit tests:

```bash
python -m unittest test_logger.py
```

Or:

```bash
python test_logger.py
```

## Log Levels

- `DEBUG`: Detailed information for debugging
- `INFO`: General informational messages
- `WARNING`: Warning messages for potentially problematic situations
- `ERROR`: Error messages for serious problems

## Output Format

Log messages are formatted as:

```
[YYYY-MM-DD HH:MM:SS] [LoggerName] LEVEL: message
```

Example:

```
[2025-10-25 14:30:45] [MyApp] INFO: Application started
```