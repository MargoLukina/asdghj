import unittest
import math

from rectangle import area as rect_area, perimeter as rect_perimeter
from square import area as sq_area, perimeter as sq_perimeter
from treangle import area as tri_area, perimeter as tri_perimeter
from circle import area as circ_area, perimeter as circ_perimeter



class RectangleTestCase(unittest.TestCase):
    def test_area_normal(self):
        self.assertEqual(rect_area(10, 5), 50)

    def test_area_zero(self):
        self.assertEqual(rect_area(10, 0), 0)

    def test_perimeter_normal(self):
        self.assertEqual(rect_perimeter(10, 5), 30)


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(sq_area(7), 49)

    def test_perimeter(self):
        self.assertEqual(sq_perimeter(7), 28)


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circ_area(3), math.pi * 9, places=5)

    def test_perimeter(self):
        self.assertAlmostEqual(circ_perimeter(3), 2 * math.pi * 3, places=5)


class TriangleTestCase(unittest.TestCase):
    def test_area_base_height(self):
        self.assertAlmostEqual(tri_area(3, 5), 7.5, places=5)

    def test_perimeter_three_sides(self):
        self.assertEqual(tri_perimeter(3, 4, 5), 12)

if __name__ == '__main__':
    unittest.main()
