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
        self.assertAlmostEqual(area(0.5), 0.7853981633974483)

    @unittest.expectedFailure
    def test_area_negative(self):
        """Проверяет, что отрицательный радиус вызывает ошибку"""
        with self.assertRaises(ValueError):
            area(-1)

    def test_area_string(self):
        """Проверяет, что строка вместо радиуса вызывает ошибку."""
        with self.assertRaises(TypeError):
            area("2")

    def test_area_list(self):
        """Проверяет, что список вместо радиуса вызывает ошибку."""
        with self.assertRaises(TypeError):
            area([])

    def test_area_zero_float(self):
        """Проверяет площадь круга с нулевым дробным радиусом."""
        self.assertEqual(area(0.0), 0.0)

    @unittest.expectedFailure
    def test_area_negative_float(self):
        """Проверяет, что отрицательный дробный радиус вызывает ошибку."""
        with self.assertRaises(ValueError):
            area(-0.5)

    def test_area_text(self):
        """Проверяет, что текст вместо радиуса вызывает ошибку."""
        with self.assertRaises(TypeError):
            area("abc")

    def test_area_list_non_empty(self):
        """Проверяет, что непустой список вместо радиуса вызывает ошибку."""
        with self.assertRaises(TypeError):
            area([2])


class CirclePerimeterTestCase(unittest.TestCase):
    def test_perimeter(self):
        """Проверяет длину окружности с радиусом 1."""
        self.assertAlmostEqual(perimeter(1), 6.283185307179586)

    def test_perimeter_float(self):
        """Проверяет длину окружности с дробным радиусом."""
        self.assertAlmostEqual(perimeter(0.5), 3.141592653589793)

    def test_perimeter_zero(self):
        """Проверяет длину окружности с нулевым радиусом."""
        self.assertEqual(perimeter(0), 0)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        """Проверяет, что отрицательный радиус вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(-1)

    def test_perimeter_string(self):
        """Проверяет, что строка вместо радиуса вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter("2")

    def test_perimeter_list(self):
        """Проверяет, что список вместо радиуса вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter([])

    def test_perimeter_zero_float(self):
        """Проверяет длину окружности с нулевым дробным радиусом."""
        self.assertEqual(perimeter(0.0), 0.0)

    @unittest.expectedFailure
    def test_perimeter_negative_float(self):
        """Проверяет, что отрицательный дробный радиус вызывает ошибку."""
        with self.assertRaises(ValueError):
            perimeter(-0.5)

    def test_perimeter_text(self):
        """Проверяет, что текст вместо радиуса вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter("abc")

    def test_perimeter_list_non_empty(self):
        """Проверяет, что непустой список вместо радиуса вызывает ошибку."""
        with self.assertRaises(TypeError):
            perimeter([2])

