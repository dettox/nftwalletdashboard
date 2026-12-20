# test_nftwalletdashboard.py
"""
Tests for nftwalletdashboard module.
"""

import unittest
from nftwalletdashboard import nftwalletdashboard

class Testnftwalletdashboard(unittest.TestCase):
    """Test cases for nftwalletdashboard class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = nftwalletdashboard()
        self.assertIsInstance(instance, nftwalletdashboard)
        
    def test_run_method(self):
        """Test the run method."""
        instance = nftwalletdashboard()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
