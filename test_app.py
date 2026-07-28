import unittest
from app import greet, farewell

class TestApp(unittest.TestCase):
    def test_greet(self):
        result = greet("Arjun")
        self.assertIn("Arjun", result)
        self.assertIn("AIDI 2004", result)

    def test_farewell(self):
        result = farewell("Arjun")
        self.assertIn("Arjun", result)

if __name__ == "__main__":
    unittest.main()
