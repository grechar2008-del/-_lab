import unittest

from src.square import area, perimeter


class SquareAreaTestCase(unittest.TestCase):
    def test_area(self):
        """Проверяет площадь квадрата со стороной 5."""
        self.assertEqual(area(5), 25)

    def test_area_zero(self):
        """Проверяет площадь квадрата с нулевой стороной."""
        self.assertEqual(area(0), 0)

    def test_area_float(self):
        """Проверяет площадь квадрата с дробной стороной."""
        self.assertAlmostEqual(area(1.5), 2.25)

    def test_area_string(self):
        """Проверяет, что строка вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            area("5")


class SquarePerimeterTestCase(unittest.TestCase):
    def test_perimeter(self):
        """Проверяет периметр квадрата со стороной 5."""
        self.assertEqual(perimeter(5), 20)

    @unittest.expectedFailure
    def test_perimeter_string(self):
        """Проверяет, что строка вместо стороны вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter("5")

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        """Проверяет, что отрицательная сторона вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(-3)
