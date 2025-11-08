import unittest
from triangle import perimeter, area


class TriangleTestCase(unittest.TestCase):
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
        self.assertEqual(res, 10)

    def test_area_positive_2(self):
        res = area(2, 10)
        self.assertEqual(res, 10)

    def test_area_positive_3(self):
        res = area(1, 500)
        self.assertEqual(res, 250)

    def test_area_positive_4(self):
        res = area(5000, 8)
        self.assertEqual(res, 20000)

    def test_area_negative_1(self):
        res = area(-10, 2)
        self.assertEqual(res, -10)

    def test_area_negative_2(self):
        res = area(-2, 10)
        self.assertEqual(res, -10)

    def test_area_negative_3(self):
        res = area(-1, 500)
        self.assertEqual(res, -250)

    def test_area_negative_4(self):
        res = area(-5000, -8)
        self.assertEqual(res, 20000)

    def test_area_float_1(self):
        res = area(0.5, 8)
        self.assertEqual(res, 2)

    def test_area_float_2(self):
        res = area(8, 0.5)
        self.assertEqual(res, 2)

    def test_area_float_3(self):
        res = area(1, 0.08)
        self.assertEqual(res, 0.04)

    def test_area_float_4(self):
        res = area(0.0, 0.0)
        self.assertEqual(res, 0.0)
#Area ends
    def test_perimeter_zero(self):
        res = perimeter(0, 0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_positive_1(self):
        res = perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_perimeter_positive_2(self):
        res = perimeter(500, 500, 500)
        self.assertEqual(res, 1500)

    def test_perimeter_positive_3(self):
        res = perimeter(4, 0, 0)
        self.assertEqual(res, 4)

    def test_perimeter_positive_4(self):
        res = perimeter(0, 0, 4)
        self.assertEqual(res, 4)

    def test_perimeter_negative_1(self):
        res = perimeter(-3, -4, -5)
        self.assertEqual(res, -12)

    def test_perimeter_negative_2(self):
        res = perimeter(-500, 500, 500)
        self.assertEqual(res, 500)

    def test_perimeter_negative_3(self):
        res = perimeter(-4, 0, 0)
        self.assertEqual(res, -4)

    def test_perimeter_negative_4(self):
        res = perimeter(-1000, -1000, -1000)
        self.assertEqual(res, -3000)

    def test_perimeter_float_1(self):
        res = perimeter(0.3, 0.4, 0.5)
        self.assertEqual(res, 1.2)

    def test_perimeter_float_2(self):
        res = perimeter(0.005, 500, 500)
        self.assertEqual(res, 1000.005)

    def test_perimeter_float_3(self):
        res = perimeter(4.0, 0, 0)
        self.assertEqual(res, 4.0)

    def test_perimeter_float_4(self):
        res = perimeter(0.0, 0.0, 0.0)
        self.assertEqual(res, 0.0)



if __name__ == '__main__':
    unittest.main()
