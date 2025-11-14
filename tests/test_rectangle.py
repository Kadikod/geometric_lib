import unittest
from rectangle import perimeter, area

class RectangleTestCase(unittest.TestCase):
    # Testing area function with zero and edge cases

    def test_area_zero(self):
        res = area(0, 0)
        self.assertEqual(res, 0)

    def test_area_one_side_zero(self):
        res = area(0, 10)
        self.assertEqual(res, 0)

    def test_area_other_side_zero(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_area_positive_1(self):
        res = area(10, 2)
        self.assertEqual(res, 20)

    def test_area_positive_2(self):
        res = area(2, 10)
        self.assertEqual(res, 20)

    def test_area_positive_3(self):
        res = area(1, 500)
        self.assertEqual(res, 500)

    def test_area_positive_4(self):
        res = area(5000, 8)
        self.assertEqual(res, 40000)

    # Testing area with negative side values
    def test_area_negative_1(self):
        res = area(-10, 2)
        self.assertEqual(res, -20)

    def test_area_negative_2(self):
        res = area(-2, 10)
        self.assertEqual(res, -20)

    def test_area_negative_3(self):
        res = area(-1, 500)
        self.assertEqual(res, -500)

    def test_area_negative_4(self):
        res = area(-5000, -8)
        self.assertEqual(res, 40000)

    # Testing area with floating-point side values
    def test_area_float_1(self):
        res = area(0.5, 8)
        self.assertEqual(res, 4)

    def test_area_float_2(self):
        res = area(8, 0.5)
        self.assertEqual(res, 4)

    def test_area_float_3(self):
        res = area(0.04, 0.2)
        self.assertEqual(res, 0.008)

    def test_area_float_4(self):
        res = area(0.0, 5)
        self.assertEqual(res, 0.0)

    # Testing perimeter function with various inputs

    def test_perimeter_zero(self):
        res = perimeter(0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_positive_1(self):
        res = perimeter(3, 4)
        self.assertEqual(res, 14)

    def test_perimeter_positive_2(self):
        res = perimeter(500, 500)
        self.assertEqual(res, 2000)

    def test_perimeter_positive_3(self):
        res = perimeter(4, 2)
        self.assertEqual(res, 12)

    def test_perimeter_positive_4(self):
        res = perimeter(2, 4)
        self.assertEqual(res, 12)

    # Testing perimeter with negative side values
    def test_perimeter_negative_1(self):
        res = perimeter(-3, -4)
        self.assertEqual(res, -14)

    def test_perimeter_negative_2(self):
        res = perimeter(-50, 50)
        self.assertEqual(res, 0)

    def test_perimeter_negative_3(self):
        res = perimeter(-4, 0)
        self.assertEqual(res, -8)

    def test_perimeter_negative_4(self):
        res = perimeter(-10, -10)
        self.assertEqual(res, -40)

    # Testing perimeter with floating-point side values
    def test_perimeter_float_1(self):
        res = perimeter(0.3, 0.4)
        self.assertEqual(res, 1.4)

    def test_perimeter_float_2(self):
        res = perimeter(0.005, 500)
        self.assertEqual(res, 1000.01)

    def test_perimeter_float_3(self):
        res = perimeter(0.001, 5)
        self.assertEqual(res, 10.002)

    def test_perimeter_float_4(self):
        res = perimeter(0.0, 0.0)
        self.assertEqual(res, 0.0)



if __name__ == '__main__':
    unittest.main()