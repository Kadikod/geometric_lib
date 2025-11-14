import unittest
from square import perimeter, area

class SquareTestCase(unittest.TestCase):
    # Testing area function with various inputs

    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_area_positive_1(self):
        res = area(10)
        self.assertEqual(res, 100)

    def test_area_positive_2(self):
        res = area(2)
        self.assertEqual(res, 4)

    def test_area_positive_3(self):
        res = area(500)
        self.assertEqual(res, 250000)

    def test_area_positive_4(self):
        res = area(8)
        self.assertEqual(res, 64)

    # Testing area with negative side values
    def test_area_negative_1(self):
        res = area(-10)
        self.assertEqual(res, 100)

    def test_area_negative_2(self):
        res = area(-2)
        self.assertEqual(res, 4)

    def test_area_negative_3(self):
        res = area(-500)
        self.assertEqual(res, 250000)

    def test_area_negative_4(self):
        res = area(-8)
        self.assertEqual(res, 64)

    # Testing area with floating-point side values
    def test_area_float_1(self):
        res = area(0.5)
        self.assertEqual(res, 0.25)

    def test_area_float_2(self):
        res = area(0.001)
        self.assertEqual(res, 0.000001)

    def test_area_float_3(self):
        res = area(2.63)
        self.assertAlmostEqual(res, 6.9169)

    def test_area_float_4(self):
        res = area(0.0)
        self.assertEqual(res, 0.0)

    # Testing perimeter function with various inputs

    def test_perimeter_zero(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_positive_1(self):
        res = perimeter(3)
        self.assertEqual(res, 12)

    def test_perimeter_positive_2(self):
        res = perimeter(500)
        self.assertEqual(res, 2000)

    def test_perimeter_positive_3(self):
        res = perimeter(4)
        self.assertEqual(res, 16)

    def test_perimeter_positive_4(self):
        res = perimeter(5)
        self.assertEqual(res, 20)

    # Testing perimeter with negative side values
    def test_perimeter_negative_1(self):
        res = perimeter(-3)
        self.assertEqual(res, -12)

    def test_perimeter_negative_2(self):
        res = perimeter(-500)
        self.assertEqual(res, -2000)

    def test_perimeter_negative_3(self):
        res = perimeter(-4)
        self.assertEqual(res, -16)

    def test_perimeter_negative_4(self):
        res = perimeter(-1000)
        self.assertEqual(res, -4000)

    # Testing perimeter with floating-point side values
    def test_perimeter_float_1(self):
        res = perimeter(0.3)
        self.assertEqual(res, 1.2)

    def test_perimeter_float_2(self):
        res = perimeter(0.005)
        self.assertEqual(res, 0.02)

    def test_perimeter_float_3(self):
        res = perimeter(4.0)
        self.assertEqual(res, 16.0)

    def test_perimeter_float_4(self):
        res = perimeter(0.0)
        self.assertEqual(res, 0.0)


if __name__ == '__main__':
    unittest.main()