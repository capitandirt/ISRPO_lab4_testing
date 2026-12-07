import math
import unittest

def area(r):
    return math.pi**2 * r

def perimeter(r):
    return 2 * math.pi * r

class RectangleTestCase(unittest.TestCase):
    def test_SmallArea(self):
        res = area(6)
        self.assertEqual(res, 6 * math.pi**2)

    def test_ZeroArea(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_BigNumbers(self):
        res = area(2**32)
        self.assertEqual(res, 2**32 * math.pi**2)

    def test_MinimalArea(self):
        res = area(1)
        self.assertEqual(res, math.pi**2)
    
    def test_SmallPerimeter(self):
        res = perimeter(6)
        self.assertEqual(res, 12 * math.pi)

    def test_ZeroPerimeter(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_BigPerimeter(self):
        res = perimeter(2**32)
        self.assertEqual(res, 2**33 * math.pi)