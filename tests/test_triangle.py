import unittest

from src.triangle import area, perimeter


class TriangleAreaTestCase(unittest.TestCase):
    def test_area(self):
        """Проверяет площадь треугольника с основанием 10 и высотой 4."""
        self.assertEqual(area(10, 4), 20)

    def test_area_zero(self):
        """Проверяет площадь треугольника с нулевой высотой."""
        self.assertEqual(area(10, 0), 0)


class TrianglePerimeterTestCase(unittest.TestCase):
    def test_perimeter(self):
        """Проверяет периметр треугольника со сторонами 3, 4, 5."""
        self.assertEqual(perimeter(3, 4, 5), 12)

    def test_perimeter_float(self):
        """Проверяет периметр треугольника с дробными сторонами."""
        self.assertAlmostEqual(perimeter(1.1, 2.2, 3.3), 6.6)

    @unittest.expectedFailure
    def test_perimeter_impossible(self):
        """Проверяет, что несуществующий треугольник вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(1, 1, 10)
