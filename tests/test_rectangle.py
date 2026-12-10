import unittest

from src.rectangle import area, perimeter


class RectangleAreaTestCase(unittest.TestCase):
    def test_area(self):
        """Проверяет площадь прямоугольника 10 на 5."""
        self.assertEqual(area(10, 5), 50)

    def test_area_zero(self):
        """Проверяет площадь прямоугольника с нулевой стороной."""
        self.assertEqual(area(10, 0), 0)

    @unittest.expectedFailure
    def test_area_negative(self):
        """Проверяет, что отрицательная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            area(-10, 5)

    @unittest.expectedFailure
    def test_area_string(self):
        """Проверяет, что строка вместо числа вызывает ошибку."""
        with self.assertRaises(TypeError):
            area("2", 3)


class RectanglePerimeterTestCase(unittest.TestCase):
    def test_perimeter(self):
        """Проверяет периметр прямоугольника 10 на 5."""
        self.assertEqual(perimeter(10, 5), 30)

    def test_perimeter_float(self):
        """Проверяет периметр прямоугольника с дробными сторонами."""
        self.assertAlmostEqual(perimeter(1.5, 2.5), 8.0)

    @unittest.expectedFailure
    def test_perimeter_string(self):
        """Проверяет, что строки вместо сторон вызывают ошибку."""
        with self.assertRaises(TypeError):
            perimeter("10", "5")

