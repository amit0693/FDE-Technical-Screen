# test_sort.py
import unittest
from sort import sort

class TestPackageSorting(unittest.TestCase):

    def test_standard(self):
        self.assertEqual(sort(50, 50, 50, 10), "STANDARD")

    def test_bulky_by_dimension(self):
        self.assertEqual(sort(150, 50, 50, 10), "SPECIAL")

    def test_bulky_by_volume(self):
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")

    def test_heavy(self):
        self.assertEqual(sort(50, 50, 50, 25), "SPECIAL")

    def test_rejected_both(self):
        self.assertEqual(sort(200, 200, 200, 25), "REJECTED")

    def test_edge_case_exact_volume(self):
        # Exactly 1,000,000 cm³ should be bulky
        self.assertEqual(sort(100, 100, 100, 19.9), "SPECIAL")

    def test_edge_case_exact_mass(self):
        # Exactly 20 kg should be heavy
        self.assertEqual(sort(40, 40, 40, 20), "SPECIAL")

if __name__ == "__main__":
    unittest.main()
