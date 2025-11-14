import unittest
from math import pi as pi
from circle import perimeter, area

class CircleTestCase(unittest.TestCase):
    # Testing area function with various inputs

    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_area_positive_1(self):
        res = area(10)
        self.assertEqual(res, 100 * pi)

    def test_area_positive_2(self):
        res = area(2)
        self.assertEqual(res, 4 * pi)

    def test_area_positive_3(self):
        res = area(50)
        self.assertEqual(res, 2500 * pi)

    def test_area_positive_4(self):
        res = area(3000)
        self.assertEqual(res, 9000000 * pi)

    # Testing area with negative radius values
    def test_area_negative_1(self):
        res = area(-10)
        self.assertEqual(res, 100 * pi)

    def test_area_negative_2(self):
        res = area(-2)
        self.assertEqual(res, 4 * pi)

    def test_area_negative_3(self):
        res = area(-500)
        self.assertEqual(res, 250000 * pi)

    def test_area_negative_4(self):
        res = area(-8)
        self.assertEqual(res, 64 * pi)

    # Testing area with floating-point radius values
    def test_area_float_1(self):
        res = area(0.5)
        self.assertEqual(res, 0.25 * pi)

    def test_area_float_2(self):
        res = area(0.02)
        self.assertAlmostEqual(res, 0.0004 * pi, places = 10)

    def test_area_float_3(self):
        res = area(2.63)
        self.assertAlmostEqual(res, 6.9169 * pi, places = 10)

    def test_area_float_4(self):
        res = area(0.0)
        self.assertEqual(res, 0.0)

    # Testing perimeter function with various inputs

    def test_perimeter_zero(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_positive_1(self):
        res = perimeter(3)
        self.assertEqual(res, 6 * pi)

    def test_perimeter_positive_2(self):
        res = perimeter(500)
        self.assertEqual(res, 1000 * pi)

    def test_perimeter_positive_3(self):
        res = perimeter(6)
        self.assertEqual(res, 12 * pi)

    def test_perimeter_positive_4(self):
        res = perimeter(4)
        self.assertEqual(res, 8 * pi)

    # Testing perimeter with negative radius values
    def test_perimeter_negative_1(self):
        res = perimeter(-3)
        self.assertEqual(res, -6 * pi)

    def test_perimeter_negative_2(self):
        res = perimeter(-500)
        self.assertEqual(res, -1000 * pi)

    def test_perimeter_negative_3(self):
        res = perimeter(-4)
        self.assertEqual(res, -8 * pi)

    def test_perimeter_negative_4(self):
        res = perimeter(-1000)
        self.assertEqual(res, -2000 * pi)

    # Testing perimeter with floating-point radius values
    def test_perimeter_float_1(self):
        res = perimeter(0.3)
        self.assertEqual(res, 0.6 * pi)

    def test_perimeter_float_2(self):
        res = perimeter(0.005)
        self.assertEqual(res, 0.01 * pi)

    def test_perimeter_float_3(self):
        res = perimeter(4.0)
        self.assertEqual(res, 8.0 * pi)

    def test_perimeter_float_4(self):
        res = perimeter(0.0)
        self.assertEqual(res, 0.0)


if __name__ == '__main__':
    unittest.main()