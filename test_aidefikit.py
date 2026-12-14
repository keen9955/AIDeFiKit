# test_aidefikit.py
"""
Tests for AIDeFiKit module.
"""

import unittest
from aidefikit import AIDeFiKit

class TestAIDeFiKit(unittest.TestCase):
    """Test cases for AIDeFiKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AIDeFiKit()
        self.assertIsInstance(instance, AIDeFiKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AIDeFiKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
