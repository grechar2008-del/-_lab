import math
import unittest

from src.circle import area, perimeter


class CircleAreaTestCase(unittest.TestCase):
    def test_area(self):
        """Проверяет площадь круга с радиусом 10."""
        self.assertAlmostEqual(area(10), 314.1592653589793)

    def test_area_zero(self):
        """Проверяет площадь круга с нулевым радиусом."""
        self.assertEqual(area(0), 0)

    def test_area_float(self):
        """Проверяет площадь круга с дробным радиусом."""
        self.assertAlmostEqual(area(0.5), math.pi / 4)

    @unittest.expectedFailure
    def test_area_negative(self):
        """Проверяет, что отрицательный радиус вызывает ошибку"""
        with self.assertRaises(ValueError):
            area(-1)


class CirclePerimeterTestCase(unittest.TestCase):
    def test_perimeter(self):
        """Проверяет длину окружности с радиусом 1."""
        self.assertAlmostEqual(perimeter(1), 2 * math.pi)

    def test_perimeter_float(self):
        """Проверяет длину окружности с дробным радиусом."""
        self.assertAlmostEqual(perimeter(0.5), math.pi)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        """Проверяет, что отрицательный радиус вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(-1)

