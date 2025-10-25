"""
Unit tests for the logging utility.
"""

import unittest
from io import StringIO
import sys
from logger import Logger, LogLevel


class TestLogger(unittest.TestCase):
    """Test cases for the Logger class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.logger = Logger(name="TestLogger", level=LogLevel.DEBUG)
        self.captured_output = StringIO()
        self.original_stderr = sys.stderr
        sys.stderr = self.captured_output
    
    def tearDown(self):
        """Clean up after tests."""
        sys.stderr = self.original_stderr
        self.captured_output.close()
    
    def test_debug_message(self):
        """Test that debug messages are logged correctly."""
        self.logger.debug("Debug test")
        output = self.captured_output.getvalue()
        self.assertIn("DEBUG: Debug test", output)
        self.assertIn("[TestLogger]", output)
    
    def test_info_message(self):
        """Test that info messages are logged correctly."""
        self.logger.info("Info test")
        output = self.captured_output.getvalue()
        self.assertIn("INFO: Info test", output)
        self.assertIn("[TestLogger]", output)
    
    def test_warning_message(self):
        """Test that warning messages are logged correctly."""
        self.logger.warning("Warning test")
        output = self.captured_output.getvalue()
        self.assertIn("WARNING: Warning test", output)
        self.assertIn("[TestLogger]", output)
    
    def test_error_message(self):
        """Test that error messages are logged correctly."""
        self.logger.error("Error test")
        output = self.captured_output.getvalue()
        self.assertIn("ERROR: Error test", output)
        self.assertIn("[TestLogger]", output)
    
    def test_log_level_filtering(self):
        """Test that log level filtering works correctly."""
        self.logger.set_level(LogLevel.WARNING)
        
        # These should not appear
        self.logger.debug("Debug test")
        self.logger.info("Info test")
        
        # These should appear
        self.logger.warning("Warning test")
        self.logger.error("Error test")
        
        output = self.captured_output.getvalue()
        self.assertNotIn("DEBUG:", output)
        self.assertNotIn("INFO:", output)
        self.assertIn("WARNING: Warning test", output)
        self.assertIn("ERROR: Error test", output)
    
    def test_logger_name(self):
        """Test that logger name appears in output."""
        custom_logger = Logger(name="CustomName")
        custom_logger.info("Test message")
        output = self.captured_output.getvalue()
        self.assertIn("[CustomName]", output)
    
    def test_timestamp_in_output(self):
        """Test that timestamp appears in output."""
        self.logger.info("Test message")
        output = self.captured_output.getvalue()
        # Check for timestamp format (YYYY-MM-DD HH:MM:SS)
        self.assertRegex(output, r'\[\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\]')


if __name__ == "__main__":
    unittest.main()
