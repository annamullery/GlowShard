# test_glowshard.py
"""
Tests for GlowShard module.
"""

import unittest
from glowshard import GlowShard

class TestGlowShard(unittest.TestCase):
    """Test cases for GlowShard class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = GlowShard()
        self.assertIsInstance(instance, GlowShard)
        
    def test_run_method(self):
        """Test the run method."""
        instance = GlowShard()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
