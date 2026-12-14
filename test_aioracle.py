# test_aioracle.py
"""
Tests for AIOracle module.
"""

import unittest
from aioracle import AIOracle

class TestAIOracle(unittest.TestCase):
    """Test cases for AIOracle class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AIOracle()
        self.assertIsInstance(instance, AIOracle)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AIOracle()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
